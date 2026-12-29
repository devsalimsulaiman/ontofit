"""Regenerate every number in the paper.

Usage:
  python scripts/reproduce.py PATH/TO/SEPON.owx [--out results]

SEPON has no licence, so it is not included here. Download V1.0.0 (OWL/XML) from
https://bioportal.bioontology.org/ontologies/SEPON and pass its path; the script
checks it against the SHA-256 the paper used. KGX builds come from the pinned
KG-BioPortal release (see ontofit.loaders.KGB_RELEASE).
"""
import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEPON_SHA256 = "b2661de66a5366fbedce221d0869152e57a4a06d05286f4e798e818eb7f58f5c"
LISTS = ["refs/sepsis3_definition.csv", "refs/mimic_sepsis_variables.csv", "refs/ssc2026_concepts.csv",
         "refs/archive/sepsis3_definition_sofa1996.csv", "refs/archive/ssc2021_concepts.csv"]
PEERS = ["SEPON", "HFO", "CMO", "PNADO", "STO-DRAFT", "ACVD_ONTOLOGY", "IDO", "ID-AMR", "CVDO", "LABO", "CKDO"]
AUDIT_DATE = "2026-12-07"  # the date the BioPortal metadata were read


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sepon_owl")
    ap.add_argument("--out", default=str(ROOT / "results"))
    ap.add_argument("--cache", default=str(ROOT / ".cache"))
    a = ap.parse_args()
    digest = hashlib.sha256(Path(a.sepon_owl).read_bytes()).hexdigest()
    if digest != SEPON_SHA256:
        print(f"warning: {a.sepon_owl} has SHA-256 {digest}, not the file the paper used ({SEPON_SHA256}).")
    os.environ["ONTOFIT_AS_OF"] = AUDIT_DATE
    sys.path.insert(0, str(ROOT / "src"))
    from ontofit.cli import run_audit, run_compare
    from ontofit.loaders import fetch_kgx
    out, cache = Path(a.out), Path(a.cache)
    refs = [ROOT / r for r in LISTS]
    run_audit(a.sepon_owl, refs, out / "SEPON_owl", ROOT / "meta" / "SEPON.yaml", cache)
    folders = [str(fetch_kgx(p, cache / "kgx")) for p in PEERS]
    run_compare(folders, refs, out / "compare", cache)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "review_stats.py"), str(out / "review" / "stats.json")], check=True)
    print("Done. Paper figures: results/SEPON_owl/summary.json, results/compare/comparison.csv, results/review/stats.json")


if __name__ == "__main__":
    main()
