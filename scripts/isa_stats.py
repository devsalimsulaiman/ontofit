"""Share of SEPON subclass links that are valid "is a", from the two reviewers' blind ratings.

Usage: python scripts/isa_stats.py [OUT.json]
Reads results/review/isa_sample_ratings.csv: 100 links drawn at random (seed 20261229) from the
2,306 subclass links between named SEPON classes (scripts/make_isa_sheets.py), rated independently
by two reviewers as "Valid is a", "Not is a" or "Unsure". Agreement uses the independent ratings;
joint_verdict holds the verdict settled together where they differed (blank until settled).
"""
import csv, json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from review_stats import agreement, wilson  # noqa: E402

CATS = ["Valid is a", "Not is a", "Unsure"]
POPULATION = 2306


def share(k, n):
    return {"count": k, "of": n, "pct": round(100 * k / n, 1), "wilson_95ci": wilson(k, n),
            "links_in_population_estimate": round(POPULATION * k / n)}


def main(out=None):
    with open(ROOT / "results" / "review" / "isa_sample_ratings.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    a = [r["reviewer_a"] for r in rows]; b = [r["reviewer_b"] for r in rows]
    n = len(rows)
    joint = [r["joint_verdict"] for r in rows]
    pending = sum(1 for j in joint if not j)
    res = {"population_links": POPULATION, "sample": n, "seed": 20261229,
           "counts": {"reviewer_a": dict(Counter(a)), "reviewer_b": dict(Counter(b))},
           "agreement": agreement(a, b, cats=CATS),
           "not_is_a": {"reviewer_a": share(a.count("Not is a"), n), "reviewer_b": share(b.count("Not is a"), n),
                        "both_reviewers": share(sum(x == y == "Not is a" for x, y in zip(a, b)), n),
                        "either_reviewer": share(sum("Not is a" in (x, y) for x, y in zip(a, b)), n)},
           "joint_verdicts_pending": pending}
    if not pending:
        res["not_is_a"]["final"] = share(joint.count("Not is a"), n)
        res["counts"]["final"] = dict(Counter(joint))
    txt = json.dumps(res, indent=1)
    if out:
        Path(out).write_text(txt + "\n", encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main(*sys.argv[1:2])
