"""Blind rating sheets for review round 2.

1. ``recheck`` - the rows that still need a verdict, one identical workbook per
   reviewer: SSC 2021 concepts that are not in the reviewed lists, and reviewed rows
   where the tool now shows more than one candidate class that the reviewers did not see.
2. ``external`` - a stratified random sample of the reviewed rows for an
   independent third rater, without any of the authors' verdicts.

Usage:
  python scripts/make_blind_sheets.py OWL_RESULTS_DIR OUT_DIR
"""
import csv
import random
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

VERDICTS = ["Correct", "Broader or narrower", "Wrong", "No suitable class (correct rejection)", "Missed: SEPON has it"]
SEED = 20261228

RULES = """Decision rules (read before rating)

Each row is one clinical concept from a guideline, a clinical definition or an ICU data set.
Decide whether the Sepsis Ontology (SEPON V1.0.0) has a class that represents it.
Choose one verdict per row in the yellow column.

Correct: the shown class means the same thing as the concept, as it would be used to code
  that concept in ICU data or in the guideline. Judge meaning, not wording.
  - A laboratory variable is matched by the class for that test or measurement of the analyte
    (for example "Serum Creatinine Measurement" for "Creatinine").
  - A drug is matched by the class for that drug, whatever its salt or stereo-form label.
  - A score is matched by the class for that score.
Broader or narrower: the class is a more general or more specific kind of the same thing
  (for example "Heparin" for "Unfractionated heparin"; "Delayed Capillary Refill Time" for
  "Capillary refill time").
Wrong: the class means something else, including a device for a therapy, a gene or protein
  for a test, or a combined score for a single score.
No suitable class (correct rejection): no class is shown, or the shown class is not suitable,
  and you find no suitable SEPON class either.
Missed: SEPON has it: a SEPON class fits the concept (Correct by the rules above) but is not the
  one shown. Write that class in "SEPON class you chose". Check the "Other candidate classes"
  and "Other close SEPON classes" columns, and search SEPON on BioPortal:
  https://bioportal.bioontology.org/ontologies/SEPON

Rate alone. Do not look at anyone else's ratings or discuss rows until you have finished.
Use the Note column when you are unsure, and say why.
"""

COLS = [("row_id", "Row", 8), ("list", "List", 16), ("concept", "Clinical concept", 34),
        ("context", "Source / context", 34), ("class_label", "Class shown by the tool", 40),
        ("other_candidates", "Other candidate classes (same term)", 40),
        ("suggestions", "Other close SEPON classes (similarity)", 50)]


def _sheet(rows, out: Path, title: str, intro: str) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Instructions"
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=14)
    lines = intro.splitlines() + [""] + RULES.splitlines()
    for i, line in enumerate(lines, start=3):
        ws.cell(row=i, column=1, value=line)
    ws.column_dimensions["A"].width = 115
    lists = wb.create_sheet("Lists")
    for i, v in enumerate(VERDICTS, start=1):
        lists.cell(row=i, column=1, value=v)
    lists.sheet_state = "hidden"
    rs = wb.create_sheet("Rate")
    head, fill, inp = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="305496"), PatternFill("solid", fgColor="FFF2CC")
    cols = COLS + [("verdict", "Your verdict", 30), ("chosen", "SEPON class you chose", 34), ("note", "Note", 40)]
    for j, (_, name, w) in enumerate(cols, start=1):
        c = rs.cell(row=1, column=j, value=name); c.font = head; c.fill = fill
        c.alignment = Alignment(wrap_text=True, vertical="top")
        rs.column_dimensions[c.column_letter].width = w
    for i, r in enumerate(rows, start=2):
        for j, (k, _, _) in enumerate(cols, start=1):
            c = rs.cell(row=i, column=j, value=r.get(k, ""))
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if k in ("verdict", "chosen", "note"):
                c.fill = inp
    dv = DataValidation(type="list", formula1=f"Lists!$A$1:$A${len(VERDICTS)}", allow_blank=True)
    rs.add_data_validation(dv)
    dv.add(f"H2:H{len(rows) + 1}")
    rs.freeze_panes = "D2"
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)


def _cov(results: Path) -> dict:
    rows = {}
    for f in results.glob("coverage_*.csv"):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            rows[r["concept_id"]] = r
    return rows


def _ctx(r) -> str:
    return r.get("source", "")


def _shown(r) -> dict:
    """What the tool shows; related-tier matches are shown as loose suggestions only."""
    return {"class_label": r["class_label"] if r["tier"] in ("exact", "core", "fuzzy", "related") else "",
            "other_candidates": r.get("other_candidates", ""), "suggestions": r.get("suggestions", "")}


def main(results: str, out: str) -> None:
    results, out = Path(results), Path(out)
    cov = _cov(results)
    here = Path(__file__).resolve().parent.parent
    mapping = list(csv.DictReader(open(here / "results/editions/edition_mapping.csv", encoding="utf-8")))
    reviewed = list(csv.DictReader(open(here / "results/review/SEPON_review_ratings.csv", encoding="utf-8")))
    names = {"Sepsis-3": "Sepsis-3 (SOFA-2)", "MIMIC-Sepsis": "MIMIC-Sepsis", "SSC 2026": "SSC 2026"}

    # 1. re-check rows for both reviewers
    rc = []
    for m in mapping:
        if m["status"].startswith("pending"):
            r = cov[m["concept_id"]]
            rc.append({"key": m["concept_id"], "list": m["list"], "concept": m["concept"], "context": _ctx(r), **_shown(r)})
    for v in reviewed:
        r = cov.get(v["concept_id"])
        if not r or r.get("ambiguous") != "True" or v["covered"] == "True":
            continue
        # a reviewed row that was not judged covered, but the tool now lists other candidates
        rc.append({"key": v["concept_id"], "list": names[v["list"]], "concept": v["concept"], "context": _ctx(r), **_shown(r)})
    for i, r in enumerate(rc, start=1):
        r["row_id"] = f"R{i:02d}"
    key_rows = [{"row_id": r["row_id"], "concept_id": r["key"], "list": r["list"], "concept": r["concept"]} for r in rc]
    for who in ("Reviewer A", "Reviewer B"):
        _sheet(rc, out / f"Round2_recheck_{who.replace(' ', '_')}.xlsx", f"SEPON review, round 2: {who}",
               f"{len(rc)} rows. Rate each one alone, as in round 1. About 15 minutes.")
    _write(key_rows, out / "Round2_recheck_KEY_do_not_send.csv")

    # 2. stratified sample for an external rater
    rng = random.Random(SEED)
    strata: dict = {}
    for v in reviewed:
        proposed = cov[v["concept_id"]]["tier"] in ("exact", "core", "fuzzy")
        strata.setdefault((v["list"], proposed), []).append(v)
    total = sum(len(s) for s in strata.values())
    sample = []
    for k in sorted(strata):
        n = round(50 * len(strata[k]) / total)
        sample += rng.sample(sorted(strata[k], key=lambda x: x["concept_id"]), n)
    rng.shuffle(sample)
    ext, key = [], []
    for i, v in enumerate(sample, start=1):
        r = cov[v["concept_id"]]
        ext.append({"row_id": f"E{i:02d}", "list": names[v["list"]], "concept": v["concept"], "context": _ctx(r), **_shown(r)})
        key.append({"row_id": f"E{i:02d}", "concept_id": v["concept_id"], "list": v["list"], "concept": v["concept"]})
    _sheet(ext, out / "External_rater_sample_50.xlsx", "SEPON coverage: independent rating of a sample",
           f"{len(ext)} rows, drawn at random (seed {SEED}) from the 245 reviewed concepts, stratified by list "
           "and by whether the tool proposed a class. About 45 minutes. You do not see anyone else's ratings.")
    _write(key, out / "External_rater_sample_KEY_do_not_send.csv")
    print(f"recheck rows: {len(rc)}; external sample: {len(ext)}")


def _write(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:3])
