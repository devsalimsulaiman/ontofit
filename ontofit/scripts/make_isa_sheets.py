"""Blind sheets for rating a random sample of SEPON subclass links as valid "is a" or not.

Usage: python scripts/make_isa_sheets.py SEPON.owx OUTDIR [N=100]
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation
from ontofit.loaders import load

o = load(sys.argv[1]); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
N = int(sys.argv[3]) if len(sys.argv) > 3 else 100
links = sorted((c, p) for c, ps in o.parents.items() for p in ps if c in o.classes and p in o.classes)
random.seed(20261229); sample = random.sample(links, N)
d = lambda c: ((o.classes[c].definitions or [''])[0] or '')[:250]
RULES = [
 'Task: for each link, decide whether the subclass link is a valid "is a" (subsumption) relation.',
 'Valid "is a": every instance of the child class is, by definition, also an instance of the parent class. Example: Norepinephrine is a Vasopressor.',
 'Not "is a": the child is only grouped under, related to, measured by, used for or part of the parent. Examples: a gene listed under an etiology; a laboratory measurement listed under a biomarker role; a drug listed under a procedure.',
 'Unsure: the labels and definitions do not let you decide.',
 'Judge the link itself, not the quality of the labels. Do not look at the other reviewer\'s sheet or discuss items until both sheets are returned.',
 f'{N} links were drawn at random (seed 20261229) from the {len(links)} subclass links between named SEPON classes.']
for who in ('Reviewer_A', 'Reviewer_B'):
    wb = Workbook(); ws = wb.active; ws.title = 'Instructions'
    ws['A1'] = f'SEPON subclass-link sample: {who.replace("_", " ")}'; ws['A1'].font = Font(bold=True)
    for i, r in enumerate(RULES, 3):
        ws.cell(i, 1, r).alignment = Alignment(wrap_text=True)
    ws.column_dimensions['A'].width = 120
    rs = wb.create_sheet('Rate')
    hdr = ['Link', 'Child class', 'Child definition', 'Parent class', 'Parent definition', 'Your verdict', 'Note']
    for j, h in enumerate(hdr, 1): rs.cell(1, j, h).font = Font(bold=True)
    for i, (c, p) in enumerate(sample, 2):
        for j, v in enumerate([f'L{i-1:03d}', o.label(c), d(c), o.label(p), d(p)], 1):
            rs.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical='top')
    dv = DataValidation(type='list', formula1='"Valid is a,Not is a,Unsure"', allow_blank=True)
    rs.add_data_validation(dv); dv.add(f'F2:F{N+1}')
    for col, w in zip('ABCDEFG', (7, 28, 50, 28, 50, 14, 30)): rs.column_dimensions[col].width = w
    rs.freeze_panes = 'A2'
    wb.save(out / f'IsA_sample_{who}.xlsx')
print('links', len(links), 'sample', N)
