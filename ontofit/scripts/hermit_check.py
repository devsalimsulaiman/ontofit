"""Check SEPON with HermiT (OWL 2 DL, direct semantics) through the copy bundled with Owlready2.

Usage: python scripts/hermit_check.py SEPON.owx OUTDIR
Needs Java and `pip install owlready2 rdflib`. The OWL/XML file is converted to RDF/XML first
(Owlready2 load, rdflib re-serialisation), because 107 class declarations use IRI=":NNNNN",
which the OWL API bundled with HermiT 1.3.8 rejects. Three runs: the ontology as published,
without the two Related_Gene_Is assertions, and without the domain and range of Related_Gene_Is.
"""
import subprocess, sys
from pathlib import Path
import owlready2, rdflib
from rdflib.namespace import RDFS

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
NS = 'http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#'
onto = owlready2.get_ontology(src.as_uri()).load()
onto.save(file=str(out / '_owlready.owl'), format='rdfxml')
g = rdflib.Graph(); g.parse(out / '_owlready.owl', format='xml')
p = rdflib.URIRef(NS + 'Related_Gene_Is')
asr = set(g.triples((None, p, None)))
dr = set(g.triples((p, RDFS.domain, None))) | set(g.triples((p, RDFS.range, None)))
variants = {'as_published': set(), 'without_Related_Gene_Is_assertions': asr, 'without_Related_Gene_Is_domain_range': dr}
H = Path(owlready2.__file__).parent / 'hermit'
lines = [f'HermiT 1.3.8.1099 (OWL 2 DL, direct semantics) bundled with owlready2 {owlready2.VERSION}; jar {H / "HermiT.jar"}', f'{len(g)} triples']
for name, drop in variants.items():
    gv = rdflib.Graph()
    for t in g:
        if t not in drop: gv.add(t)
    f = out / f'_{name}.owl'; gv.serialize(f, format='xml')
    r = subprocess.run(['java', '-Xmx3000M', '-cp', f'{H}:{H}/HermiT.jar', 'org.semanticweb.HermiT.cli.CommandLine', '-k', '-U', f.as_uri()],
                       capture_output=True, text=True)
    txt = r.stdout + r.stderr
    res = 'INCONSISTENT' if 'InconsistentOntologyException' in txt else ('consistent' if 'is satisfiable' in txt else 'error')
    unsat = [l.strip() for l in r.stdout.splitlines() if l.startswith('\t') and 'owl:Nothing' not in l]
    lines.append(f'{name}: {res}; unsatisfiable classes: ' + ('not computable (inconsistent)' if res == 'INCONSISTENT' else str(len(unsat))))
    f.unlink()
(out / '_owlready.owl').unlink()
(out / 'hermit_check.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8'); print('\n'.join(lines))
