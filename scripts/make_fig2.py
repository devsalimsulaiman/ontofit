"""Fig. 2 of the paper: MIMIC-Sepsis variables with a suitable SEPON class, by clinical area.

Usage: python scripts/make_fig2.py [OUT.png]

Reads the final verdicts in results/review/SEPON_review_ratings.csv and the clinical
area of each variable in refs/mimic_sepsis_variables.csv. Needs matplotlib.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
COVERED = {"Correct", "Missed: SEPON has it"}
NAMES = {"vital": "Vital signs", "laboratory": "Laboratory", "demographic": "Demographic",
         "treatment": "Treatment", "blood_gas": "Blood gas", "hemodynamic": "Haemodynamic monitoring",
         "respiratory": "Respiratory and ventilation", "outcome": "Outcome", "neurological": "Neurological",
         "microbiology": "Microbiology", "renal": "Renal", "score": "Severity score"}


def counts():
    with open(ROOT / "refs" / "mimic_sepsis_variables.csv", encoding="utf-8") as fh:
        area = {r["concept_id"]: r["category"] for r in csv.DictReader(fh)}
    with open(ROOT / "results" / "review" / "SEPON_review_ratings.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["list"] == "MIMIC-Sepsis"]
    total = Counter(area[r["concept_id"]] for r in rows)
    covered = Counter(area[r["concept_id"]] for r in rows if r["final_verdict"] in COVERED)
    return sorted(((NAMES.get(k, k), covered[k], n) for k, n in total.items()), key=lambda r: (r[1] / r[2], r[2]))


def main(out="results/figures/fig2_mimic_by_area.png"):
    rows = counts()
    plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.linewidth": 0.6})
    fig, ax = plt.subplots(figsize=(3.45, 2.7))
    ink, mark, track = "#1f2937", "#2a5c9a", "#e5e7eb"
    y = range(len(rows))
    ax.barh(y, [1] * len(rows), color=track, height=0.62, zorder=1)
    ax.barh(y, [c / t for _, c, t in rows], color=mark, height=0.62, zorder=2)
    for i, (_, c, t) in enumerate(rows):
        ax.text(1.02, i, f"{c}/{t}", va="center", ha="left", color=ink, fontsize=7)
    ax.set_yticks(list(y), [r[0] for r in rows], color=ink)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.5, 1.0], ["0%", "50%", "100%"])
    ax.tick_params(axis="both", length=0, colors=ink)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#9ca3af")
    ax.set_xlabel("Variables with a confirmed SEPON class (covered / total)", color=ink)
    fig.tight_layout()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print("saved", out, "| laboratory", next(f"{c}/{t}" for n, c, t in rows if n == "Laboratory"))


if __name__ == "__main__":
    main(*sys.argv[1:2])
