from pathlib import Path

import pytest

from ontofit.coverage import RefConcept, coverage, core, summarise
from ontofit.loaders import load_kgx, load_owl
from ontofit.metadata import fair_checks
from ontofit.structure import label_hygiene, structure_metrics

FIX = Path(__file__).parent / "fixtures"


@pytest.fixture
def kgx():
    return load_kgx(FIX / "toy")


def test_kgx_loads_classes_and_properties(kgx):
    assert "Sepsis" in {c.label for c in kgx.classes.values()}
    assert "ex:has_symptom" in kgx.properties
    assert "ex:has_symptom" not in kgx.classes


def test_structure(kgx):
    s = structure_metrics(kgx)
    assert s["classes"] == 8
    assert [r["label"] for r in s["roots"]] == ["Sepsis"]
    assert s["max_depth"] == 3
    assert s["multi_parent_classes"] == 1
    assert s["orphans"] == 1  # Lonely
    hollow = {h["label"] for h in s["hollow_categories"]}
    assert hollow == {"Septic Shock"}  # sibling Diagnosis has children


def test_hygiene(kgx):
    h = label_hygiene(kgx)
    assert h["style_issues"]["underscore"]["count"] == 1


def test_core_normalisation():
    assert core("Serum Creatinine Measurement") == "creatinine"
    assert core("MAP") == "mean arterial pressure"


def test_coverage_tiers(kgx):
    refs = [RefConcept("1", "Septic shock", [], "c", "s"),
            RefConcept("2", "Creatinine", [], "lab", "s"),
            RefConcept("3", "qSOFA", [], "score", "s"),
            RefConcept("4", "Urine output", [], "renal", "s")]
    rows = {r["concept"]: r for r in coverage(kgx, refs)}
    assert rows["Septic shock"]["tier"] == "exact"
    assert rows["Septic shock"]["is_leaf"] is True
    assert rows["Creatinine"]["tier"] == "core"
    assert rows["qSOFA"]["tier"] == "related"
    assert rows["Urine output"]["tier"] == "none"
    s = summarise(list(rows.values()))
    assert s["covered"] == 2 and s["coverage"] == 0.5


def test_owl_loader_reads_annotations():
    o = load_owl(FIX / "toy.ttl")
    c = o.classes["http://example.org/toy#Shock"]
    assert c.label == "Septic Shock" and c.definitions and c.synonyms
    assert ("http://example.org/toy#Shock", "http://example.org/toy#hasMarker",
            "http://example.org/toy#Lactate") in o.relations
    assert o.parents["http://example.org/toy#Shock"] == {"http://example.org/toy#Sepsis"}


def test_fair_checks():
    from datetime import date
    r = {f["check"]: f["result"] for f in fair_checks(
        {"license": "", "status": "alpha", "released": "2024-05-14"},
        "http://www.semanticweb.org/x#", today=date(2026, 12, 7))}
    assert r["license"] == "fail" and r["status"] == "fail"
    assert r["recent_update"] == "fail" and r["persistent_iris"] == "fail"
    assert r["publication"] == "unknown"


def test_horned_loader_functional_syntax():
    from ontofit.loaders import load
    from ontofit.structure import annotation_completeness
    o = load(FIX / "toy.ofn")
    c = o.classes["http://example.org/toy#Shock"]
    assert c.label == "Septic Shock"
    assert c.synonyms == ["Septic Shock", "Septic shock syndrome"]  # split on newlines
    assert c.references and not c.xrefs  # custom "reference" is not a standard xref
    assert ("http://example.org/toy#Shock", "http://example.org/toy#hasMarker",
            "http://example.org/toy#Lactate") in o.relations
    a = annotation_completeness(o)
    assert a["punned_individuals"] == 1
    assert a["with_distinct_synonym"] == round(1 / 3, 3)


def test_owl_header_metadata_and_absent_license():
    from ontofit.loaders import load
    o = load(FIX / "logic.ofn")
    assert o.meta["version"] == "1.2.3" and "license" not in o.meta and o.meta_complete


def test_consistency_finds_unsatisfiable_class_and_clashing_individuals():
    from ontofit.consistency import check
    from ontofit.loaders import load
    r = check(load(FIX / "logic.ofn"))
    assert r["decided"]
    assert [c["label"] for c in r["unsatisfiable_classes"]] == ["Chimera"]
    # swapped domain/range types il6gene as a gene product and il6 as a gene
    assert {b["individual"].rsplit("#", 1)[1] for b in r["inconsistent_individuals"]} == {"il6gene", "il6"}


def test_consistency_not_decided_outside_fragment(kgx):
    from ontofit.consistency import check
    assert check(kgx)["decided"] is False


def test_all_candidates_kept_label_before_synonym():
    from ontofit.loaders import load
    o = load(FIX / "logic.ofn")
    row = coverage(o, [RefConcept("1", "Glucose", [], "lab", "s")])[0]
    assert row["tier"] == "exact" and row["class_label"] == "Glucose"
    assert row["ambiguous"] is True and row["n_candidates"] == 2
    assert "Blood glucose" in row["other_candidates"]


def test_missing_metadata_is_unknown_not_fail():
    r = {f["check"]: f["result"] for f in fair_checks({}, None)}
    assert set(r.values()) == {"unknown"}


def test_fair_checks_use_audit_date():
    r = {f["check"]: f for f in fair_checks({"released": "2024-05-14", "audit_date": "2026-12-07"}, None)}
    assert r["recent_update"]["value"].endswith("(31 months ago)")


def test_audit_report_is_deterministic(tmp_path):
    from ontofit.cli import run_audit
    ref = tmp_path / "r.csv"
    ref.write_text("concept_id,label,synonyms,category,role,source\n1,Glucose,,lab,,s\n2,Gene,,x,,s\n", encoding="utf-8")
    a = run_audit(str(FIX / "logic.ofn"), [ref], tmp_path / "a")
    b = run_audit(str(FIX / "logic.ofn"), [ref], tmp_path / "b")
    ra, rb = (tmp_path / "a" / "report.md").read_text(), (tmp_path / "b" / "report.md").read_text()
    import difflib
    assert ra == rb, "".join(difflib.unified_diff(ra.splitlines(True), rb.splitlines(True)))
    assert a["inputs"]["sha256"] == b["inputs"]["sha256"]
    lic = next(f for f in a["fair"] if f["check"] == "license")
    assert lic["result"] == "fail" and lic["source"] == "ontology file header"


def test_input_checksums_ignore_line_endings(tmp_path):
    """A Windows checkout (CRLF) records the same reference-list checksums as the release (LF)."""
    from ontofit.cli import _inputs
    lf = Path(__file__).resolve().parents[1] / "refs" / "sepsis3_definition.csv"
    crlf = tmp_path / "sepsis3_definition.csv"
    crlf.write_bytes(lf.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    a = _inputs(str(lf), None, [lf], None, tmp_path)["sha256"]["refs/sepsis3_definition.csv"]
    b = _inputs(str(crlf), None, [crlf], None, tmp_path)["sha256"]["refs/sepsis3_definition.csv"]
    assert a == b
