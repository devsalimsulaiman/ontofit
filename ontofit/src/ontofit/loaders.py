"""Load an ontology from a KG-BioPortal KGX build or from an OWL/RDF file."""
from __future__ import annotations

import csv
import io
import tarfile
import urllib.request
from pathlib import Path

from .model import OntClass, Ontology

import os

# KG-BioPortal release used for the paper. Pinned so that every run reads the same
# builds; set ONTOFIT_KGB_RELEASE=latest (or another tag) to use a different one.
KGB_RELEASE = os.environ.get("ONTOFIT_KGB_RELEASE", "data-2026.12.01-35")
KGB_BASE = ("https://github.com/ncbo/kg-bioportal/releases/latest/download" if KGB_RELEASE == "latest"
            else f"https://github.com/ncbo/kg-bioportal/releases/download/{KGB_RELEASE}")
VOCAB_PREFIXES = ("dc:", "dcterms:", "xsd:", "rdfs:", "rdf:", "skos:", "owl:", "OIO:", "oboInOwl:", "IAO:")
SCHEMA_PREDICATES = {"rdfs:domain", "rdfs:range", "rdfs:subPropertyOf", "owl:versionIRI",
                     "owl:inverseOf", "biolink:subproperty_of"}
# Edges that describe bookkeeping rather than a relation between two classes.
IGNORED_PREDICATES = {"rdfs:isDefinedBy", "skos:inScheme", "skos:topConceptOf", "skos:hasTopConcept"}

csv.field_size_limit(2**31 - 1)


class UnknownOntology(LookupError):
    """The acronym is not in KG-BioPortal. ``suggestions`` holds (acronym, name) pairs."""

    def __init__(self, acronym: str, suggestions: list[tuple[str, str]] | None = None):
        self.acronym = acronym
        self.suggestions = suggestions or []
        msg = f"'{acronym}' is not a BioPortal acronym that KG-BioPortal provides."
        if self.suggestions:
            msg += " Did you mean: " + "; ".join(f"{a} ({n})" if n else a for a, n in self.suggestions) + "?"
        super().__init__(msg)


def _get(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "ontofit"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def kgbioportal_url(acronym: str) -> str:
    """Look up the current KGX tarball URL for an ontology in graph_urls.tsv."""
    table = _get(f"{KGB_BASE}/graph_urls.tsv").decode()
    for line in table.splitlines():
        cols = line.split("\t")
        if cols and cols[0] == acronym and len(cols) > 1 and cols[1]:
            return cols[1]
    raise UnknownOntology(acronym)


def _stats_entries(cache: Path | None = None) -> list[dict]:
    import yaml

    path = cache / "onto_stats.yaml" if cache else None
    if path and path.exists():
        raw = path.read_bytes()
    else:
        raw = _get(f"{KGB_BASE}/onto_stats.yaml")
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
    data = yaml.safe_load(raw)
    return data.get("ontologies", []) if isinstance(data, dict) else data


def kgbioportal_stats(acronym: str, cache: Path | None = None) -> dict:
    """Return the onto_stats.yaml entry (version, license, counts) for an ontology."""
    for entry in _stats_entries(cache):
        if entry.get("id") == acronym:
            return entry
    raise KeyError(acronym)


def suggest_acronyms(query: str, cache: Path | None = None, k: int = 3) -> list[tuple[str, str]]:
    """Close KG-BioPortal acronyms for a mistyped one, matching acronyms and full names
    (so "SEPSIS" finds SEPON, the Sepsis Ontology)."""
    from rapidfuzz import fuzz

    q = query.strip().lower()
    scored = []
    for e in _stats_entries(cache):
        acr, name = str(e.get("id", "")), str(e.get("name") or "")
        words = name.lower().replace("(", " ").replace(")", " ").split()
        score = max(fuzz.ratio(q, acr.lower()),
                    max((fuzz.ratio(q, w) for w in words), default=0) - 5,
                    fuzz.partial_ratio(q, name.lower()) - 10 if len(q) > 3 else 0)
        scored.append((score, acr, name))
    scored.sort(key=lambda t: (-t[0], t[1]))
    return [(a, n) for sc, a, n in scored[:k] if sc >= 60]


def fetch_kgx(acronym: str, dest: Path) -> Path:
    """Download and unpack an ontology's KGX build; return the folder."""
    out = dest / acronym
    if (out / f"{acronym}_nodes.tsv").exists():
        return out
    out.mkdir(parents=True, exist_ok=True)
    data = _get(kgbioportal_url(acronym), timeout=600)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for m in tf.getmembers():
            name = Path(m.name).name
            if m.isfile() and name.endswith(".tsv"):
                f = tf.extractfile(m)
                (out / name).write_bytes(f.read())
    return out


def _split(v: str) -> list[str]:
    return [s.strip() for s in v.split("|") if s.strip()] if v else []


def load_kgx(folder: Path, name: str | None = None) -> Ontology:
    folder = Path(folder)
    nodes_f = next(folder.glob("*_nodes.tsv"))
    edges_f = next(folder.glob("*_edges.tsv"))
    name = name or nodes_f.name.removesuffix("_nodes.tsv")
    onto = Ontology(name=name, source=f"KGX:{folder}")

    with open(nodes_f, newline="", encoding="utf-8") as fh:
        nodes = list(csv.DictReader(fh, delimiter="\t"))
    with open(edges_f, newline="", encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh, delimiter="\t"))

    prop_ids = {e["subject"] for e in edges if e["predicate"] in SCHEMA_PREDICATES}
    for n in nodes:
        nid = n["id"]
        if nid in prop_ids:
            onto.properties[nid] = n.get("name", "")
            continue
        if nid.startswith(VOCAB_PREFIXES):
            continue
        syns = []
        for col in ("synonym", "exact_synonym", "broad_synonym", "narrow_synonym", "related_synonym"):
            syns += _split(n.get(col, ""))
        onto.classes[nid] = OntClass(
            id=nid,
            label=(n.get("name") or "").strip(),
            synonyms=syns,
            definitions=_split(n.get("description", "")),
            xrefs=_split(n.get("xref", "")),
            deprecated=(n.get("deprecated", "").lower() == "true"),
        )

    for e in edges:
        s, p, o = e["subject"], e["predicate"], e["object"]
        if p in ("biolink:subclass_of", "skos:broader", "skos:narrower"):
            if p == "skos:narrower":
                s, o = o, s
            if s in onto.classes and o in onto.classes and s != o:
                onto.parents[s].add(o)
        elif p in IGNORED_PREDICATES:
            continue
        elif p in SCHEMA_PREDICATES:
            if p in ("rdfs:domain", "rdfs:range"):
                onto.relations.append((s, p, o))
        elif s in onto.classes and o in onto.classes:
            onto.relations.append((s, e.get("relation") or p, o))
    # KGX writes some non-class IRIs as nodes (custom annotation properties, the
    # version IRI). They have no label and take part in no class edge; drop them so
    # class counts agree with the OWL file.
    linked = set(onto.parents) | {p for ps in onto.parents.values() for p in ps}
    linked |= {x for s, _, o in onto.relations for x in (s, o)}
    for cid in [c for c, oc in onto.classes.items() if not oc.label and c not in linked]:
        onto.non_class_nodes.append(cid)
        del onto.classes[cid]
    _make_deterministic(onto)
    return onto


def load_owl(path: Path, name: str | None = None) -> Ontology:
    """Load OWL/RDF with rdflib. Reads labels, definitions, synonyms, xrefs and
    named subclass links; existential restrictions become relations."""
    import rdflib
    from rdflib.namespace import OWL, RDF, RDFS, SKOS

    g = rdflib.Graph()
    g.parse(str(path))
    onto = Ontology(name=name or Path(path).stem, source=f"OWL:{path}", has_annotations=True)

    def local(u) -> str:
        s = str(u)
        return s.rsplit("#", 1)[-1].rsplit("/", 1)[-1].lower()

    ann_props = set(g.subjects(RDF.type, OWL.AnnotationProperty))
    def_props = {rdflib.URIRef("http://purl.obolibrary.org/obo/IAO_0000115"), SKOS.definition}
    syn_props = {SKOS.altLabel}
    xref_props = {SKOS.exactMatch, SKOS.closeMatch, SKOS.broadMatch, SKOS.narrowMatch,
                  SKOS.relatedMatch, OWL.equivalentClass}
    for p in ann_props | set(g.predicates()):
        ln = local(p)
        if "definition" in ln:
            def_props.add(p)
        elif "synonym" in ln:
            syn_props.add(p)
        elif "xref" in ln:
            xref_props.add(p)

    for prop_type in (OWL.ObjectProperty, OWL.DatatypeProperty):
        for p in g.subjects(RDF.type, prop_type):
            onto.properties[str(p)] = str(g.value(p, RDFS.label) or local(p))

    for c in g.subjects(RDF.type, OWL.Class):
        if isinstance(c, rdflib.BNode):
            continue
        cid = str(c)
        oc = OntClass(id=cid)
        lab = g.value(c, RDFS.label) or g.value(c, SKOS.prefLabel)
        oc.label = str(lab).strip() if lab else ""
        oc.definitions = [str(o) for p in def_props for o in g.objects(c, p) if str(o).strip()]
        oc.synonyms = [str(o) for p in syn_props for o in g.objects(c, p) if str(o).strip()]
        oc.xrefs = [str(o) for p in xref_props for o in g.objects(c, p)
                    if not isinstance(o, rdflib.BNode)]
        oc.deprecated = str(g.value(c, OWL.deprecated) or "").lower() == "true"
        onto.classes[cid] = oc

    for c, sup in g.subject_objects(RDFS.subClassOf):
        cs = str(c)
        if cs not in onto.classes:
            continue
        if isinstance(sup, rdflib.BNode):
            prop = g.value(sup, OWL.onProperty)
            filler = g.value(sup, OWL.someValuesFrom) or g.value(sup, OWL.allValuesFrom)
            if prop is not None and filler is not None and not isinstance(filler, rdflib.BNode):
                onto.relations.append((cs, str(prop), str(filler)))
        elif str(sup) in onto.classes and str(sup) != cs:
            onto.parents[cs].add(str(sup))
    for p in onto.properties:
        for o in g.objects(rdflib.URIRef(p), RDFS.domain):
            onto.relations.append((p, "rdfs:domain", str(o)))
        for o in g.objects(rdflib.URIRef(p), RDFS.range):
            onto.relations.append((p, "rdfs:range", str(o)))
    _make_deterministic(onto)
    return onto


def _local(iri: str) -> str:
    return iri.rsplit("#", 1)[-1].rsplit("/", 1)[-1].lower()


def _split_multi(value: str) -> list[str]:
    """Some ontologies pack several synonyms into one literal, one per line."""
    return [v.strip() for v in value.splitlines() if v.strip()]


def load_horned(path: Path, name: str | None = None) -> Ontology:
    """Load OWL/XML, OWL functional syntax or RDF/XML with py-horned-owl.

    Annotation properties are recognised by local name (definition, synonym,
    xref, reference) as well as by the standard IRIs, because many BioPortal
    ontologies declare their own. Named individuals that pun a class IRI are
    folded into that class; property assertions between them become relations.
    """
    import pyhornedowl as ph
    from pyhornedowl import model as m

    o = ph.open_ontology(str(path))
    onto = Ontology(name=name or Path(path).stem, source=f"OWL:{path}", has_annotations=True)
    for c in o.get_classes():
        onto.classes[str(c)] = OntClass(id=str(c))
    for p in o.get_object_properties():
        onto.properties[str(p)] = ""
    for p in o.get_data_properties():
        onto.properties[str(p)] = ""

    std_def = {"http://purl.obolibrary.org/obo/IAO_0000115", "http://www.w3.org/2004/02/skos/core#definition"}
    std_syn = {"http://www.w3.org/2004/02/skos/core#altLabel"}
    std_xref = {"http://www.geneontology.org/formats/oboInOwl#hasDbXref"}
    individuals: set[str] = set()
    onto.meta_complete = True
    LICENSE_PROPS = ("http://purl.org/dc/terms/license", "http://purl.org/dc/elements/1.1/license",
                     "http://purl.org/dc/terms/rights", "http://purl.org/dc/elements/1.1/rights",
                     "http://creativecommons.org/ns#license", "http://schema.org/license")
    CHECKED = {"SubClassOf", "DisjointClasses", "ClassAssertion", "ObjectPropertyAssertion",
               "ObjectPropertyDomain", "ObjectPropertyRange", "DataPropertyDomain", "DataPropertyRange",
               "SubDataPropertyOf", "SubObjectPropertyOf"}
    LOGICAL_SKIP = {"AnnotationAssertion", "OntologyAnnotation", "SubAnnotationPropertyOf",
                    "AnnotationPropertyDomain", "AnnotationPropertyRange", "Import"}
    for a in (x.component for x in o.get_axioms()):
        kind = type(a).__name__
        if not kind.startswith("Declare") and kind not in CHECKED and kind not in LOGICAL_SKIP:
            onto.other_logical_axioms[kind] = onto.other_logical_axioms.get(kind, 0) + 1
        if isinstance(a, m.OntologyAnnotation):
            prop = str(a.annotation.property.iri)
            text = str(getattr(a.annotation.value, "literal", a.annotation.value)).strip()
            if prop == "http://www.w3.org/2002/07/owl#versionInfo":
                onto.meta["version"] = text
            elif prop in LICENSE_PROPS:
                onto.meta["license"] = text
            elif prop.endswith("/title"):
                onto.meta["title"] = text
            continue
        if isinstance(a, m.DisjointClasses):
            exprs = list(a.class_expressions)
            named = {str(e.iri) for e in exprs if isinstance(e, m.Class)}
            if len(named) == len(exprs) and len(named) > 1:
                onto.disjoint_sets.append(named)
            else:
                onto.other_logical_axioms["DisjointClasses(complex)"] = onto.other_logical_axioms.get("DisjointClasses(complex)", 0) + 1
            continue
        if isinstance(a, m.AnnotationAssertion):
            subj = str(a.subject)
            prop = str(a.annotation.property.iri)
            val = a.annotation.value
            text = str(getattr(val, "literal", val))
            if subj in onto.properties and prop.endswith("#label"):
                onto.properties[subj] = text
                continue
            c = onto.classes.get(subj)
            if c is None:
                continue
            ln = _local(prop)
            if prop == "http://www.w3.org/2000/01/rdf-schema#label":
                c.label = c.label or text.strip()
            elif prop == "http://www.w3.org/2004/02/skos/core#prefLabel":
                c.label = c.label or text.strip()
            elif prop in std_def or "definition" in ln:
                c.definitions.append(text)
            elif prop in std_syn or "synonym" in ln:
                c.synonyms += _split_multi(text)
            elif prop in std_xref or "xref" in ln or ln.endswith("match"):
                c.xrefs.append(text)
            elif "reference" in ln or "source" in ln:
                c.references.append(text)
            elif prop == "http://www.w3.org/2002/07/owl#deprecated":
                c.deprecated = text.lower() == "true"
        elif isinstance(a, m.SubClassOf):
            sub, sup = a.sub_class, a.super_class
            if not isinstance(sub, m.Class):
                continue
            sid = str(sub.iri)
            if isinstance(sup, m.Class):
                if str(sup.iri) != sid:
                    onto.parents[sid].add(str(sup.iri))
            elif isinstance(sup, (m.ObjectSomeValuesFrom, m.ObjectAllValuesFrom)) and isinstance(sup.class_expression, m.Class):
                prop = str(getattr(sup.object_property_expression, "iri", sup.object_property_expression))
                onto.relations.append((sid, prop, str(sup.class_expression.iri)))
                if isinstance(sup, m.ObjectSomeValuesFrom):
                    onto.restrictions.append((sid, prop, str(sup.class_expression.iri)))
                else:
                    onto.other_logical_axioms["SubClassOf(ObjectAllValuesFrom)"] = onto.other_logical_axioms.get("SubClassOf(ObjectAllValuesFrom)", 0) + 1
            else:
                onto.other_logical_axioms["SubClassOf(complex)"] = onto.other_logical_axioms.get("SubClassOf(complex)", 0) + 1
        elif isinstance(a, m.ClassAssertion):
            individuals.add(str(a.individual.iri))
            if isinstance(a.class_expression, m.Class):
                onto.class_assertions[str(a.individual.iri)].add(str(a.class_expression.iri))
            else:
                onto.other_logical_axioms["ClassAssertion(complex)"] = onto.other_logical_axioms.get("ClassAssertion(complex)", 0) + 1
        elif isinstance(a, m.ObjectPropertyAssertion):
            onto.relations.append((str(a.source.iri), str(a.object_property_expression.iri), str(a.target.iri)))
            onto.property_assertions.append((str(a.source.iri), str(a.object_property_expression.iri), str(a.target.iri)))
        elif isinstance(a, m.ObjectPropertyDomain) and isinstance(a.class_expression, m.Class):
            onto.relations.append((str(a.object_property_expression.iri), "rdfs:domain", str(a.class_expression.iri)))
        elif isinstance(a, m.ObjectPropertyRange) and isinstance(a.class_expression, m.Class):
            onto.relations.append((str(a.object_property_expression.iri), "rdfs:range", str(a.class_expression.iri)))
    onto.individuals = len(individuals)
    onto.punned_individuals = len(individuals & set(onto.classes))
    _make_deterministic(onto)
    return onto


def _make_deterministic(onto: Ontology) -> None:
    """py-horned-owl returns axioms in an order that changes between runs. Sort
    classes by IRI and every annotation list, so that ties (for example two classes
    sharing a synonym) are broken the same way every time."""
    onto.classes = dict(sorted(onto.classes.items()))
    for c in onto.classes.values():
        for attr in ("synonyms", "definitions", "xrefs", "references"):
            v = getattr(c, attr, None)
            if isinstance(v, list):
                setattr(c, attr, sorted(dict.fromkeys(v)))
    onto.relations.sort()
    onto.restrictions.sort()
    onto.property_assertions.sort()
    onto.disjoint_sets.sort(key=sorted)


def load(source: str | Path, cache: Path = Path(".cache")) -> Ontology:
    """Load from a KG-BioPortal acronym, a KGX folder, or an OWL file."""
    p = Path(source)
    if p.is_dir():
        return load_kgx(p)
    if p.is_file():
        if p.suffix.lower() in (".ttl", ".nt", ".n3", ".jsonld"):
            return load_owl(p)
        return load_horned(p)
    acronym = str(source).strip()
    try:
        folder = fetch_kgx(acronym, cache / "kgx")
    except UnknownOntology:
        try:
            hints = suggest_acronyms(acronym, cache)
        except Exception:  # offline: no list to suggest from
            hints = []
        raise UnknownOntology(acronym, hints) from None
    return load_kgx(folder, name=acronym)
