"""Agreement and coverage statistics for the paper, from the released ratings.

Usage: python scripts/review_stats.py [OUT.json]

Reads results/review/SEPON_review_ratings.csv and results/editions/edition_mapping.csv.
Everything in the paper's Tables 2 and 4 and the agreement text comes from here.
"""
import csv
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COVERED = {"Correct", "Missed: SEPON has it"}
CATS = ["Correct", "Broader or narrower", "Wrong", "No match, correctly", "Missed: SEPON has it"]
SEED = 20261228


def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


def _kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return po, pe, (None if pe == 1 else (po - pe) / (1 - pe))


def _ac1(a, b, cats):
    n, q = len(a), len(cats)
    po = sum(x == y for x, y in zip(a, b)) / n
    pi = {c: (a.count(c) + b.count(c)) / (2 * n) for c in cats}
    pe = sum(p * (1 - p) for p in pi.values()) / (q - 1)
    return (po - pe) / (1 - pe)


# When the tool proposed a class, "No match, correctly" cannot be given (there is
# a match to judge), but "Missed: SEPON has it" can (the tool proposed the wrong
# class and SEPON has the right one). PABAK and AC1 on those rows therefore use
# the four possible categories; the first-pass figures use all five.
PROPOSED_CATS = [c for c in CATS if c != "No match, correctly"]


def agreement(a, b, cats=CATS, boot=2000):
    po, pe, k = _kappa(a, b)
    q = len(cats)
    rng = random.Random(SEED)
    ks = []
    idx = list(range(len(a)))
    for _ in range(boot):
        s = [rng.choice(idx) for _ in idx]
        kk = _kappa([a[i] for i in s], [b[i] for i in s])[2]
        if kk is not None:
            ks.append(kk)
    ks.sort()
    ci = [round(ks[int(0.025 * len(ks))], 2), round(ks[int(0.975 * len(ks)) - 1], 2)]
    return {"n": len(a), "agreement": round(po, 3), "kappa": round(k, 2), "kappa_95ci_bootstrap": ci,
            "pabak": round((q * po - 1) / (q - 1), 2), "gwet_ac1": round(_ac1(a, b, cats), 2), "categories": q}


def confusion(a, b, cats=CATS):
    m = {x: {y: 0 for y in cats} for x in cats}
    for x, y in zip(a, b):
        m[x][y] += 1
    return m


def main(out=None):
    rows = list(csv.DictReader(open(ROOT / "results/review/SEPON_review_ratings.csv", encoding="utf-8")))
    res = {"agreement": {}, "coverage": {}, "matcher": {}, "editions": {}}
    groups = defaultdict(list)
    for r in rows:
        groups[r["list"]].append(r)
    prop_all = [r for r in rows if r["tool_class"]]
    first_all = [r for r in rows if r["reviewer_b_protocol"]]
    for name, rs in list(groups.items()) + [("overall", rows)]:
        prop = [r for r in rs if r["tool_class"]]
        first = [r for r in rs if r["reviewer_b_protocol"]]
        res["agreement"][name] = {
            "tool_proposed_matches": agreement([r["reviewer_a"] for r in prop], [r["reviewer_b_protocol"] for r in prop], cats=PROPOSED_CATS),
            "first_pass_overall": agreement([r["reviewer_a"] for r in first], [r["reviewer_b_protocol"] for r in first]),
        }
    res["agreement"]["confusion_tool_proposed"] = {"rows_reviewer_A_cols_reviewer_B": confusion(
        [r["reviewer_a"] for r in prop_all], [r["reviewer_b_protocol"] for r in prop_all])}
    res["agreement"]["confusion_first_pass"] = {"rows_reviewer_A_cols_reviewer_B": confusion(
        [r["reviewer_a"] for r in first_all], [r["reviewer_b_protocol"] for r in first_all])}
    # covered / not covered (binary) agreement on the first pass
    bin_a = ["c" if r["reviewer_a"] in COVERED else "n" for r in first_all]
    bin_b = ["c" if r["reviewer_b_protocol"] in COVERED else "n" for r in first_all]
    res["agreement"]["binary_covered_first_pass"] = agreement(bin_a, bin_b, cats=["c", "n"])

    for name, rs in groups.items():
        n = len(rs)
        lex = sum(r["tool_tier"] in ("exact", "core", "fuzzy") for r in rs)
        adj = sum(r["final_verdict"] in COVERED for r in rs)
        partial = sum(r["final_verdict"] in COVERED | {"Broader or narrower"} for r in rs)
        res["coverage"][name] = {
            "concepts": n,
            "lexical": [lex, round(100 * lex / n, 1), wilson(lex, n)],
            "adjudicated": [adj, round(100 * adj / n, 1), wilson(adj, n)],
            "sensitivity_broader_narrower_counted": [partial, round(100 * partial / n, 1), wilson(partial, n)],
        }
    # matcher precision by tier (is the tool's class the right one?) and recall
    for tier in ("exact", "core", "fuzzy", "related"):
        t = [r for r in rows if r["tool_tier"] == tier]
        ok = sum(r["final_verdict"] == "Correct" for r in t)
        res["matcher"][tier] = {"n": len(t), "correct": ok, "precision": round(ok / len(t), 2) if t else None}
    lex_rows = [r for r in rows if r["tool_tier"] in ("exact", "core", "fuzzy")]
    tp = sum(r["final_verdict"] == "Correct" for r in lex_rows)
    covered = sum(r["final_verdict"] in COVERED for r in rows)
    res["matcher"]["lexical_tiers"] = {"proposed": len(lex_rows), "correct": tp,
                                       "precision": round(tp / len(lex_rows), 2),
                                       "covered_after_review": covered, "recall": round(tp / covered, 2),
                                       "missed_by_tool_found_by_reviewers": sum(r["final_verdict"] == "Missed: SEPON has it" for r in rows)}
    # earlier editions
    em = list(csv.DictReader(open(ROOT / "results/editions/edition_mapping.csv", encoding="utf-8")))
    for lst in sorted({m["list"] for m in em}):
        ms = [m for m in em if m["list"] == lst]
        n = len(ms)
        settled = [m for m in ms if m["status"] in ("verdict reused", "rated in round 2")]
        cov = sum(m["covered"] == "True" for m in settled)
        pend = n - len(settled)
        res["editions"][lst] = {"concepts": n, "verdicts_reused": len(settled), "pending": pend,
                                "covered_settled": cov,
                                "adjudicated_range_pct": [round(100 * cov / n, 1), round(100 * (cov + pend) / n, 1)],
                                "wilson_if_none_pending_covered": wilson(cov, n)}
    text = json.dumps(res, indent=1)
    print(text)
    if out:
        Path(out).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:2])
