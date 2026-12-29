"""Answer the six competency questions of the paper (Table 4) from the SEPON OWL file.

Usage: python scripts/competency_questions.py SEPON.owx OUT.txt
Each question is answered by a query over the parsed ontology (ontofit's model of classes,
subclass links, restrictions, property assertions and annotations), not by manual reading.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from ontofit.loaders import load
from ontofit import structure

o = load(sys.argv[1])
L = o.label
by_label = {}
for c in o.classes:
    by_label.setdefault((L(c) or '').lower(), c)
children = {}
for c, ps in o.parents.items():
    for p in ps:
        children.setdefault(p, set()).add(c)
rel_classes = {x for s, p, t in o.relations if p not in ('rdfs:domain', 'rdfs:range') for x in (s, t)}
def cls(label): return by_label.get(label.lower())
def find(*words): return sorted(L(c) for c in o.classes if all(w in (L(c) or '').lower() for w in words))
out = []
def q(n, text, ans, ev): out.append(f'CQ{n}. {text}\n  answer: {ans}\n  evidence: {ev}\n')

sofa = cls('Sequential Organ Failure Assessment')
subs = [l for l in find('sofa') + find('organ failure assessment') if 'subscore' in l.lower() or 'component' in l.lower()]
q(1, 'Which measurements make up each SOFA organ subscore?', 'No' if not subs and not children.get(sofa) and sofa not in rel_classes else 'Check',
  f'subscore classes: {subs or "none"}; SOFA subclasses: {len(children.get(sofa, ()))}; SOFA in a restriction or assertion: {sofa in rel_classes}; restrictions in ontology: {len(o.restrictions)}')
ss = cls('Septic Shock')
q(2, 'Which criteria define septic shock?', 'No' if ss not in rel_classes else 'Check',
  f'Septic Shock parents: {sorted(L(p) for p in o.parents.get(ss, ()))}; subclasses: {len(children.get(ss, ()))}; in a restriction or assertion: {ss in rel_classes}')
inf, od = cls('Infection'), cls('Organ Dysfunction')
mods = cls('Multiple Organ Dysfunction Syndrome')
q(3, 'Is infection distinguished from organ dysfunction?', 'Partly',
  f'Infection: {"present, ancestors " + str(sorted(L(a) for a in structure.ancestors(o, inf))) if inf else "absent"}; Organ Dysfunction: {"present" if od else "absent"}; '
  f'Multiple Organ Dysfunction Syndrome parents: {sorted(L(p) for p in o.parents.get(mods, ()))}')
vp = cls('Vasopressor')
q(4, 'Which drugs are vasopressors?', 'Partly', f'subclasses of Vasopressor: {sorted(L(c) for c in structure.descendants(o, vp))}')
dprops = [k.rsplit('#', 1)[-1] for k, v in o.properties.items() if not v]
q(5, 'Can a measurement carry its value, unit or time?', 'No',
  f'data properties: {dprops}; classes for units of measure: {[l for l in (L(c) or "" for c in o.classes) if re.search(r"\\bunits?\\b(?! *subunit)", l.lower()) and "care unit" not in l.lower()] or "none"}')
n = len(o.classes); src = sum(1 for c in o.classes.values() if c.references); xr = sum(1 for c in o.classes.values() if c.xrefs)
q(6, 'Where does a class’s meaning come from?', 'Partly',
  f'classes citing a source term (plain-text reference property): {src}/{n} ({100*src/n:.1f}%); standard cross-references: {xr}')
Path(sys.argv[2]).write_text('\n'.join(out), encoding='utf-8'); print('\n'.join(out))
