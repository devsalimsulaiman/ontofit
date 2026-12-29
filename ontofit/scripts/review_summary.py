"""Reproduce the SEPON review figures from results/review/SEPON_review_ratings.csv.

Usage: python scripts/review_summary.py [results/review/SEPON_review_ratings.csv] [OUT.json]

Agreement uses each reviewer's own first-pass ratings, never the consensus:
  * tool-proposed matches: rows where the tool proposed a class (independent);
  * overall: those rows plus rows with no proposal whose first-pass verdict by
    Reviewer B fits the protocol (directly, or by the confirmed mapping).
Rows that Reviewer B re-rated after the instructions were clarified are left out
of kappa, because the re-check showed SEPON search results. Coverage uses the
final (adjudicated) verdicts.
"""
import csv
import json
import sys
from collections import Counter, defaultdict

COVERED = {"Correct", "Missed: SEPON has it"}


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return {"kappa": None if pe == 1 else round((po - pe) / (1 - pe), 2), "agreement": round(po, 2), "n": n}


def main(path="results/review/SEPON_review_ratings.csv", out=None):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    res = {"coverage": {}, "agreement": {}}
    groups = defaultdict(list)
    for r in rows:
        groups[r["list"]].append(r)
    for name, rs in list(groups.items()) + [("overall", rows)]:
        proposed = [r for r in rs if r["tool_class"]]
        first = [r for r in rs if r["reviewer_b_protocol"]]
        res["agreement"][name] = {
            "tool_proposed_matches": kappa([r["reviewer_a"] for r in proposed], [r["reviewer_b_protocol"] for r in proposed]),
            "first_pass_overall": kappa([r["reviewer_a"] for r in first], [r["reviewer_b_protocol"] for r in first]),
        }
        if name != "overall":
            res["coverage"][name] = {
                "concepts": len(rs),
                "shown_to_reviewers_with_a_class": len(proposed),
                "covered_by_lexical_matching": sum(r["tool_tier"] in ("exact", "core", "fuzzy") for r in rs),
                "covered_after_review": sum(r["final_verdict"] in COVERED for r in rs),
            }
    text = json.dumps(res, indent=1)
    print(text)
    if out:
        open(out, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main(*sys.argv[1:3])
