"""Check SEPON's logical consistency with HermiT (OWL 2 DL, direct semantics).

Usage: python scripts/hermit_check.py SEPON.owx OUTDIR
Needs Java, py-horned-owl (a core dependency) and `pip install owlready2 rdflib`.
HermiT 1.3.8 is the copy bundled with Owlready2.

107 IRI attributes and 307 IRI elements in the OWL/XML file use the
malformed IRI ":NNNNN", which the OWL API bundled with HermiT rejects. Two routes
are run, so that a result cannot be an artefact of one conversion:

Route A (main): repair those 307 IRIs by text edit to the ontology's own namespace,
  check with py-horned-owl that the repaired file has exactly the same axioms as
  the original (same count, same class and individual sets, the two Related_Gene_Is
  assertions present), then give the OWL/XML file to HermiT directly.
Route B (cross-check): load with Owlready2, re-serialise with rdflib as RDF/XML.

Variants: as published; only the first Related_Gene_Is assertion kept; only the
second kept; both removed; domain and range of Related_Gene_Is removed.
"""
import os, re, subprocess, sys
from pathlib import Path

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
NS = 'http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology/'
import owlready2
H = Path(owlready2.__file__).parent / 'hermit'


def hermit(f):
    r = subprocess.run(['java', '-Xmx3000M', '-cp', os.pathsep.join([str(H), str(H / 'HermiT.jar')]), 'org.semanticweb.HermiT.cli.CommandLine',
                        '-k', '-U', f.as_uri()], capture_output=True, text=True)
    txt = r.stdout + r.stderr
    if 'InconsistentOntologyException' in txt:
        return 'INCONSISTENT; unsatisfiable classes: not computable (inconsistent)'
    if 'is satisfiable' in txt or r.returncode == 0:
        unsat = [l.strip() for l in r.stdout.splitlines() if l.startswith('\t') and 'owl:Nothing' not in l]
        return f'consistent; unsatisfiable classes: {len(unsat)}'
    return 'error: ' + txt.strip().splitlines()[-1][:200]


def summary(path):
    import pyhornedowl as ph
    o = ph.open_ontology(str(path))
    ax = sorted(str(a.component) for a in o.get_axioms())
    cls = {str(c) for c in o.get_classes()}
    ind = {str(a.component) for a in o.get_axioms() if type(a.component).__name__ == 'DeclareNamedIndividual'}
    opa = [a for a in ax if a.startswith('ObjectPropertyAssertion') and 'Related_Gene_Is' in a]
    return ax, cls, ind, opa


text = src.read_text(encoding='utf-8')
fixed = re.sub(r'IRI=":([^"]*)"', lambda m: f'IRI="{NS}{m.group(1)}"', text)
n_attr = len(re.findall(r'IRI=":[^"]*"', text))
fixed, n_el = re.subn(r'<IRI>:([^<]*)</IRI>', lambda m: f'<IRI>{NS}{m.group(1)}</IRI>', fixed)
lines = [f'HermiT 1.3.8.1099 (OWL 2 DL, direct semantics), bundled with owlready2 {owlready2.VERSION}',
         f'Route A: {n_attr} IRI attributes and {n_el} IRI elements of the form ":NNNNN" repaired by text edit']
fa = out / '_A_as_published.owx'; fa.write_text(fixed, encoding='utf-8')

ax0, cls0, ind0, opa0 = summary(src)
ax1, cls1, ind1, opa1 = summary(fa)
same = len(ax0) == len(ax1) and len(cls0) == len(cls1) and len(ind0) == len(ind1) and len(opa1) == 2 and sorted(opa0) == sorted(opa1)
lines.append(f'Preservation check (py-horned-owl): original {len(ax0)} axioms, {len(cls0)} classes, {len(ind0)} named '
             f'individuals; repaired {len(ax1)} axioms, {len(cls1)} classes, {len(ind1)} named individuals; '
             f'Related_Gene_Is assertions in repaired file: {len(opa1)}; '
             f'result: {"PRESERVED" if same else "DIFFERENT"}')

OPA = re.compile(r'\s*<ObjectPropertyAssertion>\s*<ObjectProperty IRI="#Related_Gene_Is"/>.*?</ObjectPropertyAssertion>', re.S)
DR = re.compile(r'\s*<ObjectProperty(Domain|Range)>\s*<ObjectProperty IRI="#Related_Gene_Is"/>.*?</ObjectProperty\1>', re.S)
asr = [m.group(0) for m in OPA.finditer(fixed)]
assert len(asr) == 2 and len(DR.findall(fixed)) == 2
variants = {
    'as_published': fixed,
    'only_assertion_1_kept (IL6_Gene -> Interleukin-6)': fixed.replace(asr[1], '', 1),
    'only_assertion_2_kept (Interleukin-6 -> Interleukin-6)': fixed.replace(asr[0], '', 1),
    'both_assertions_removed': OPA.sub('', fixed),
    'domain_and_range_removed': DR.sub('', fixed),
}
for name, body in variants.items():
    f = out / '_A_variant.owx'; f.write_text(body, encoding='utf-8')
    lines.append(f'A {name}: {hermit(f)}')
    f.unlink()
fa.unlink()

# Route B (cross-check). Write Route A's results first, so a failure here cannot lose them.
log = out / 'hermit_check.txt'
log.write_text('\n'.join(lines) + '\n', encoding='utf-8')
import rdflib
from rdflib.namespace import RDFS
# Owlready2 strips 'file://' and opens the rest, so pass a plain path (works on Windows too)
onto = owlready2.get_ontology('file://' + src.as_posix()).load()
onto.save(file=str(out / '_B.owl'), format='rdfxml')
g = rdflib.Graph(); g.parse(out / '_B.owl', format='xml')
p = rdflib.URIRef('http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#Related_Gene_Is')
drop = {'as_published': set(), 'both_assertions_removed': set(g.triples((None, p, None))),
        'domain_and_range_removed': set(g.triples((p, RDFS.domain, None))) | set(g.triples((p, RDFS.range, None)))}
lines.append(f'Route B: Owlready2 load, rdflib RDF/XML ({len(g)} triples)')
for name, d in drop.items():
    gv = rdflib.Graph()
    for t in g:
        if t not in d: gv.add(t)
    f = out / '_B_variant.owl'; gv.serialize(f, format='xml')
    lines.append(f'B {name}: {hermit(f)}')
    f.unlink()
(out / '_B.owl').unlink()
(out / 'hermit_check.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines))
