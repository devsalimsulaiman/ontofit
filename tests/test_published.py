"""The app's published SEPON figures must match the paper's review statistics."""
import json
from pathlib import Path

import pytest

from ontofit.published import REVIEWED, content_sha256, matched_on, reviewed_for

ROOT = Path(__file__).resolve().parents[1]
REF_FILES = {
    "sepsis3_definition_sofa1996": ROOT / "refs" / "archive" / "sepsis3_definition_sofa1996.csv",
    "ssc2021_concepts": ROOT / "refs" / "archive" / "ssc2021_concepts.csv",
    "mimic_sepsis_variables": ROOT / "refs" / "mimic_sepsis_variables.csv",
    "sepsis3_definition": ROOT / "refs" / "sepsis3_definition.csv",
    "ssc2026_concepts": ROOT / "refs" / "ssc2026_concepts.csv",
}


def test_reviewed_figures_match_stats_json():
    stats = json.loads((ROOT / "results" / "review" / "stats.json").read_text(encoding="utf-8"))
    cov, ed = stats["coverage"], stats["editions"]
    pairs = {"sepsis3_definition": cov["Sepsis-3"]["adjudicated"],
             "mimic_sepsis_variables": cov["MIMIC-Sepsis"]["adjudicated"],
             "ssc2026_concepts": cov["SSC 2026"]["adjudicated"]}
    for stem, (k, _pct, (lo, hi)) in pairs.items():
        assert REVIEWED[stem][:4] == (k, cov_n(cov, stem), round(lo), round(hi))
    for stem, name in [("sepsis3_definition_sofa1996", "Sepsis-3 (SOFA 1996)"), ("ssc2021_concepts", "SSC 2021")]:
        e = ed[name]
        assert e["pending"] == 0
        assert REVIEWED[stem][:4] == (e["covered_settled"], e["concepts"],
                                      round(e["wilson_if_none_pending_covered"][0]),
                                      round(e["wilson_if_none_pending_covered"][1]))


def cov_n(cov, stem):
    return {"sepsis3_definition": cov["Sepsis-3"], "mimic_sepsis_variables": cov["MIMIC-Sepsis"],
            "ssc2026_concepts": cov["SSC 2026"]}[stem]["concepts"]


@pytest.mark.parametrize("stem", list(REF_FILES))
def test_bundled_lists_are_recognised(stem, tmp_path):
    assert content_sha256(REF_FILES[stem]) == REVIEWED[stem][4]
    # The same list with Windows line endings is still recognised.
    crlf = tmp_path / f"{stem}.csv"
    crlf.write_bytes(REF_FILES[stem].read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    assert content_sha256(crlf) == REVIEWED[stem][4]


SEPON_NS = "http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#"


def _summary(ontology="SEPON", version="V1.0.0", source="OWL:x.owx", ns=SEPON_NS, classes=1908):
    return {"ontology": ontology, "source": source,
            "fair": [{"check": "version", "value": version}, {"check": "persistent_iris", "value": ns}],
            "structure": {"classes": classes}, "coverage": {stem: {} for stem in REF_FILES}}


def test_reviewed_for_applies_only_to_sepon_v1(tmp_path):
    assert set(reviewed_for(_summary(), REF_FILES)) == set(REF_FILES)
    # Recognised by content, not by file name: SEPON1.ofn is still SEPON V1.0.0.
    assert set(reviewed_for(_summary(ontology="SEPON1", source="OWL:SEPON1.ofn"), REF_FILES)) == set(REF_FILES)
    assert reviewed_for(_summary(ns="http://purl.obolibrary.org/obo/HFO_"), REF_FILES) == {}
    assert reviewed_for(_summary(version="V1.1.0"), REF_FILES) == {}
    assert reviewed_for(_summary(classes=1950), REF_FILES) == {}
    edited = tmp_path / "ssc2026_concepts.csv"
    edited.write_text("concept_id,label\nX,Y\n", encoding="utf-8")
    got = reviewed_for(_summary(), {**REF_FILES, "ssc2026_concepts": edited})
    assert "ssc2026_concepts" not in got and len(got) == 4


def test_recorded_sepon_results_are_recognised():
    from ontofit.published import is_sepon_v1
    for folder in ("SEPON_owl", "SEPON_kgx"):
        s = json.loads((ROOT / "results" / folder / "summary.json").read_text(encoding="utf-8"))
        assert is_sepon_v1(s), folder


def test_matched_on_names_the_file():
    assert "OWL file" in matched_on(_summary()) and "Table 4" in matched_on(_summary())
    assert "KGX" in matched_on(_summary(source="KGX:/tmp/SEPON")) and "Table 6" in matched_on(_summary(source="KGX:/x"))
