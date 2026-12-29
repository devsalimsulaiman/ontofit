"""In-memory ontology model shared by every loader and analysis."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class OntClass:
    id: str
    label: str = ""
    synonyms: list[str] = field(default_factory=list)
    definitions: list[str] = field(default_factory=list)
    xrefs: list[str] = field(default_factory=list)
    # Source pointers kept in custom annotation properties (e.g. "reference"):
    # useful provenance, but not standard mappings that tools can read.
    references: list[str] = field(default_factory=list)
    deprecated: bool = False


@dataclass
class Ontology:
    """A class hierarchy plus the relations the audit needs.

    ``parents`` holds named rdfs:subClassOf links only. ``relations`` holds
    (subject, predicate, object) triples for everything else that links two
    classes (domain/range declarations, existential restrictions, disjointness).
    """

    name: str
    classes: dict[str, OntClass] = field(default_factory=dict)
    parents: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    relations: list[tuple[str, str, str]] = field(default_factory=list)
    properties: dict[str, str] = field(default_factory=dict)  # id -> label
    source: str = ""
    # True when the source format carries annotations (OWL). KGX drops most of
    # them, so annotation completeness is not reported for KGX input.
    has_annotations: bool = False
    individuals: int = 0
    punned_individuals: int = 0
    # Ontology-level annotations read from the file itself (owl:versionInfo,
    # dcterms:license ...). ``meta_complete`` is True when the whole ontology
    # header was read, so a missing field is a real absence rather than unknown.
    meta: dict = field(default_factory=dict)
    meta_complete: bool = False
    # Logical axioms kept for the satisfiability check (OWL input only).
    disjoint_sets: list = field(default_factory=list)          # list[set[str]]
    class_assertions: dict = field(default_factory=lambda: defaultdict(set))  # individual -> classes
    other_logical_axioms: dict = field(default_factory=dict)   # axiom type -> count, outside the checked fragment
    non_class_nodes: list = field(default_factory=list)  # KGX nodes dropped as not classes
    property_assertions: list = field(default_factory=list)  # (individual, property, individual)
    restrictions: list = field(default_factory=list)  # (class, property, filler) from SubClassOf(C, ObjectSomeValuesFrom(p, D))

    def children(self) -> dict[str, set[str]]:
        ch: dict[str, set[str]] = defaultdict(set)
        for c, ps in self.parents.items():
            for p in ps:
                ch[p].add(c)
        return ch

    def label(self, cid: str) -> str:
        c = self.classes.get(cid)
        return c.label if c and c.label else cid

    def active_classes(self) -> list[OntClass]:
        return [c for c in self.classes.values() if not c.deprecated]
