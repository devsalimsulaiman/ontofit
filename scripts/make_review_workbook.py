"""Build one adjudication workbook per reviewer from ontofit coverage CSVs.

Usage:
  python scripts/make_review_workbook.py RESULTS_DIR OUT_DIR "Reviewer A" "Reviewer B"

Each reviewer gets an identical workbook and fills it in independently.
`scripts/agreement.py` then compares the two files.
"""
import csv
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

VERDICTS = ["Correct", "Broader or narrower", "Wrong", "No match, correctly", "Missed: SEPON has it"]
SHEETS = {
    "coverage_sepsis3_definition.csv": "Sepsis-3",
    "coverage_mimic_sepsis_variables.csv": "MIMIC-Sepsis",
    "coverage_ssc2026_concepts.csv": "SSC 2026",
}
COLS = [("concept_id", "ID", 10), ("concept", "Clinical concept", 34), ("category", "Area", 18),
        ("tier", "Tool's match type", 14), ("class_label", "Tool's matched SEPON class", 42),
        ("suggestions", "Other close SEPON classes (similarity)", 60)]
INSTRUCTIONS = """How to review (about 2 to 3 hours in total)

Each row is a clinical concept. The tool looked for a SEPON class that means the same thing.
For every row, pick one verdict in the yellow column:

- Correct: the matched class means the same thing as the concept.
- Broader or narrower: related but not the same (for example "Heparin" for "Unfractionated heparin").
- Wrong: the matched class means something else.
- No match, correctly: the tool found nothing, and you agree SEPON has nothing suitable.
- Missed: SEPON has it: the tool found nothing (or the wrong thing) but a SEPON class does fit.
  Write that class in "Correct SEPON class". The "Other close SEPON classes" column and
  BioPortal search (bioportal.bioontology.org/ontologies/SEPON) help here.

Rules:
- Judge meaning, not wording. "Serum Creatinine Measurement" is a correct match for "Creatinine".
- Rows with match type "related" are deliberately loose suggestions; most will be Wrong or Broader.
- Work alone. Do not compare answers with the other reviewer until both files are finished.
- Use the Note column for anything uncertain.
"""


def build(results: Path, out: Path, reviewer: str) -> Path:
    wb = Workbook()
    ws = wb.active
    ws.title = "Instructions"
    ws["A1"] = f"SEPON coverage review: {reviewer}"
    ws["A1"].font = Font(bold=True, size=14)
    for i, line in enumerate(INSTRUCTIONS.splitlines(), start=3):
        ws.cell(row=i, column=1, value=line)
    ws.column_dimensions["A"].width = 110

    head = Font(bold=True, color="FFFFFF")
    head_fill = PatternFill("solid", fgColor="305496")
    input_fill = PatternFill("solid", fgColor="FFF2CC")
    lists = wb.create_sheet("Lists")
    for i, v in enumerate(VERDICTS, start=1):
        lists.cell(row=i, column=1, value=v)
    lists.sheet_state = "hidden"
    for fname, title in SHEETS.items():
        rows = list(csv.DictReader(open(results / fname, encoding="utf-8")))
        sh = wb.create_sheet(title)
        headers = [c[1] for c in COLS] + ["Verdict", "Correct SEPON class (if missed or wrong)", "Note"]
        widths = [c[2] for c in COLS] + [24, 40, 40]
        for j, (h, w) in enumerate(zip(headers, widths), start=1):
            cell = sh.cell(row=1, column=j, value=h)
            cell.font, cell.fill = head, head_fill
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            sh.column_dimensions[cell.column_letter].width = w
        # The options live on a hidden sheet: a comma inside "No match, correctly"
        # would split an inline list into two options.
        dv = DataValidation(type="list", formula1=f"Lists!$A$1:$A${len(VERDICTS)}", allow_blank=True,
                            showErrorMessage=True, error="Pick a verdict from the list")
        sh.add_data_validation(dv)
        for i, r in enumerate(rows, start=2):
            for j, (key, _, _) in enumerate(COLS, start=1):
                val = r.get(key, "")
                if key == "class_label" and r.get("tier") == "none":
                    val = ""
                c = sh.cell(row=i, column=j, value=val)
                c.alignment = Alignment(wrap_text=True, vertical="top")
            for j in range(len(COLS) + 1, len(COLS) + 4):
                sh.cell(row=i, column=j).fill = input_fill
            dv.add(sh.cell(row=i, column=len(COLS) + 1))
        sh.freeze_panes = "C2"
    path = out / f"SEPON_review_{reviewer.replace(' ', '_')}.xlsx"
    wb.save(path)
    return path


if __name__ == "__main__":
    results, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[3:] or ["Reviewer A", "Reviewer B"]:
        print(build(results, out, name))
