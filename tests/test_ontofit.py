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
