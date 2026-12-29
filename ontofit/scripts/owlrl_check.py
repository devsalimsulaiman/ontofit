"""Independent consistency check with the OWL 2 RL reasoner in owlrl.

Usage: pip install owlrl; python scripts/owlrl_check.py PATH/TO/SEPON.owx

Converts the ontology to RDF/XML with py-horned-owl, computes the OWL 2 RL closure
and prints the inconsistencies owlrl reports (for example an individual in two
disjoint classes). Used in the paper to confirm ontofit's own check.
"""
import sys
import tempfile
from pathlib import Path

import owlrl
import pyhornedowl
import rdflib

o = pyhornedowl.open_ontology_from_file(sys.argv[1])
tmp = Path(tempfile.mkdtemp()) / "onto.owl"
o.save_to_file(str(tmp), "owl")
g = rdflib.Graph()
g.parse(tmp, format="xml")
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics, axiomatic_triples=False, datatype_axioms=False).expand(g)
errs = sorted(str(e) for e in g.objects(None, rdflib.URIRef("http://www.daml.org/2002/03/agents/agent-ont#error")))
print(f"owlrl {owlrl.__version__ if hasattr(owlrl, '__version__') else ''}: {len(errs)} inconsistencies")
for e in errs:
    print(" -", e)
