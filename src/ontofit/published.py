"""Reviewed (adjudicated) figures published for SEPON V1.0.0.

The app shows these beside the tool's own lexical matches, so that it uses the same
numbers and words as the paper: "Present (tool)" is what ontofit's matching proposes;
"Suitable after review" is the share of concepts for which two independent reviewers
found a suitable SEPON class (final verdict "Correct" or "Missed: SEPON has it").
They apply only to SEPON V1.0.0 audited against the five bundled lists as published,
which are recognised by their content (line endings ignored). The figures are those of
results/review/stats.json; tests/test_published.py checks that the two agree.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ONTOLOGY = "SEPON"
VERSION = "V1.0.0"
# SEPON is recognised from the file's content, not its name (a user may save it as
# SEPON1.ofn): the namespace of its own classes, its declared version and its class count.
NAMESPACE = "http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#"
CLASSES = 1908
SOURCE_NOTE = ("Suitable after review: two independent reviewers' adjudicated verdicts for "
               "SEPON V1.0.0, as reported in the paper's coverage table (Table 4).")

# stem -> (suitable after review, concepts, Wilson 95% CI low %, high %, SHA-256 of the list
# with CRLF read as LF)
REVIEWED = {
    "sepsis3_definition_sofa1996": (19, 38, 35, 65,
                                    "c061b266e1afe28502ab3ac455fb8c085c352247b98c84d94266c41ff69911e2"),
    "ssc2021_concepts": (17, 68, 16, 36,
                         "b2573af0fdff9ff4fc9ed2741fa304bd7da5fa95591bf1a586297e71f9920b86"),
    "mimic_sepsis_variables": (41, 78, 42, 63,
                               "c6152536bd237fa33904996bfdf30f0200cd5912583477d13f2fa9863df19123"),
    "sepsis3_definition": (22, 55, 28, 53,
                           "d81436f7abe8bf6370718a650459a8a281e52f853630dc561681b1b601b0ba1b"),
    "ssc2026_concepts": (19, 112, 11, 25,
                         "69016d2425380c3ac6fe3ae11caf337b3a3ac54f2f5a8ec1b74f1e5d17d6e11c"),
}


def content_sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def _fair_value(summary: dict, key: str) -> str | None:
    for check in summary.get("fair", []):
        if check.get("check") == key:
            return check.get("value") or None
    return None


def is_sepon_v1(summary: dict) -> bool:
    """True for SEPON V1.0.0 as OWL or KGX, whatever the file is called."""
    return (_fair_value(summary, "persistent_iris") == NAMESPACE
            and _fair_value(summary, "version") == VERSION
            and summary.get("structure", {}).get("classes") == CLASSES)


def reviewed_for(summary: dict, ref_paths: dict[str, Path]) -> dict[str, tuple[int, int, int, int]]:
    """Published reviewed figures for the lists of this run, or {} if they do not apply."""
    if not is_sepon_v1(summary):
        return {}
    out = {}
    for stem, path in ref_paths.items():
        row = REVIEWED.get(stem)
        if row and stem in summary.get("coverage", {}) and content_sha256(path) == row[4]:
            out[stem] = row[:4]
    return out


def matched_on(summary: dict) -> str:
    """Which file the matching ran on, and which table of the paper it compares with."""
    src = str(summary.get("source", ""))
    if src.startswith("KGX:"):
        return ("Matched on the KGX build (labels only: KGX files carry no synonyms). "
                "Compare with the paper's peer comparison (Table 6, KGX builds); "
                "Present (tool) in Table 4 uses the OWL file and is a little higher.")
    if src.startswith("OWL:"):
        return ("Matched on the OWL file (labels and synonyms). "
                "Compare with Present (tool) in the paper's Table 4.")
    return ""
