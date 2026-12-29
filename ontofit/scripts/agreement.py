"""Compare two completed review workbooks: Cohen's kappa per sheet and overall,
adjudicated coverage, and the rows the reviewers disagree on.

Usage: python scripts/agreement.py REVIEW_A.xlsx REVIEW_B.xlsx [OUT.csv]

Adjudicated coverage counts a concept as covered when the verdict is
"Correct" or "Missed: SEPON has it". It is reported per reviewer; settle
disagreements in a consensus meeting and report the consensus numbers.
"""
import csv
import sys
from collections import Counter

from openpyxl import load_workbook

COVERED = {"Correct", "Missed: SEPON has it"}
# Free-typed words some reviewers use instead of the dropdown.
ALIASES = {"correct": "Correct", "wrong": "Wrong", "broader": "Broader or narrower",
           "narrower": "Broader or narrower", "broader or narrower": "Broader or narrower",
           "no match": "No match, correctly", "no match, correctly": "No match, correctly",
           "missed": "Missed: SEPON has it", "missed: sepon has it": "Missed: SEPON has it"}


def norm(v):
    v = (v or "").strip()
    return ALIASES.get(v.lower(), v)


def read(path):
    wb = load_workbook(path, read_only=True)
    out = {}
    for ws in wb.worksheets[1:]:
        if ws.sheet_state != "visible":
            continue
        rows = list(ws.iter_rows(values_only=True))
        hdr = rows[0]
        iv, ic = hdr.index("Verdict"), hdr.index("Clinical concept")
        out[ws.title] = {(r[0], r[ic]): norm(r[iv]) for r in rows[1:] if r[0]}
    return out


def kappa(a, b):
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def main(pa, pb, out=None):
    A, B = read(pa), read(pb)
    allA, allB, disagree = [], [], []
    for sheet in A:
        keys = [k for k in A[sheet] if A[sheet][k] and B.get(sheet, {}).get(k)]
        a = [A[sheet][k] for k in keys]
        b = [B[sheet][k] for k in keys]
        allA += a
        allB += b
        n_all = len(A[sheet])
        cov_a = sum(v in COVERED for v in A[sheet].values())
        cov_b = sum(v in COVERED for v in B[sheet].values())
        k = kappa(a, b)
        print(f"{sheet}: {len(keys)}/{n_all} rows rated by both; kappa {k:.2f}" if k is not None else sheet)
        print(f"  adjudicated coverage: A {cov_a}/{n_all} ({cov_a / n_all:.0%}), B {cov_b}/{n_all} ({cov_b / n_all:.0%})")
        disagree += [{"sheet": sheet, "id": key[0], "concept": key[1], "A": A[sheet][key], "B": B[sheet][key]}
                     for key in keys if A[sheet][key] != B[sheet][key]]
    k = kappa(allA, allB)
    if k is not None:
        print(f"Overall kappa {k:.2f} on {len(allA)} rows; {len(disagree)} disagreements")
    if out:
        with open(out, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=["sheet", "id", "concept", "A", "B"])
            w.writeheader()
            w.writerows(disagree)


if __name__ == "__main__":
    main(*sys.argv[1:4])
