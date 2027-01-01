"""Count nodes, labels and synonyms in each KGX nodes file used for the peer comparison.

Usage: python scripts/kgx_label_counts.py KGX_DIR OUT.csv
KGX_DIR holds one folder per ontology with <ACRONYM>_nodes.tsv (as cached by ontofit).
Shows whether the KG-BioPortal builds carry synonyms, i.e. whether matching on them
is effectively label-only.
"""
import csv, sys
from pathlib import Path

csv.field_size_limit(10**9)
COLS = ("synonym", "exact_synonym", "broad_synonym", "narrow_synonym", "related_synonym")
base, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = []
for d in sorted(p for p in base.iterdir() if p.is_dir()):
    f = d / f"{d.name}_nodes.tsv"
    if not f.exists():
        continue
    n = lab = syn = 0
    with open(f, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            n += 1
            lab += bool((r.get("name") or "").strip())
            syn += any((r.get(c) or "").strip() for c in COLS)
    rows.append({"ontology": d.name, "nodes": n, "nodes_with_label": lab, "nodes_with_synonym": syn,
                 "matching_basis": "labels only" if syn == 0 else "labels and synonyms (sparse)" if syn < 0.05 * n else "labels and synonyms"})
with open(out, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(out.read_text(encoding="utf-8"))
