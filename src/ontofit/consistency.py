"""Satisfiability check for the axioms an ontology actually uses.

A full description-logic reasoner (HermiT, ELK) is the general tool. Many
BioPortal ontologies, SEPON among them, use only a small fragment: named
subclass links, disjointness between named classes, class assertions on named
individuals, and domain/range declarations. For that fragment a class is
unsatisfiable exactly when it is (directly or through its ancestors) a subclass
of two classes declared disjoint, and the ontology is inconsistent exactly when
an individual is typed, directly or through domain/range, under such a pair.

``check`` reports the result *and* whether the ontology stays inside the
fragment. If it does not, the result is marked "not decided" and a real
reasoner is needed.
"""
from __future__ import annotations

from collections import defaultdict

from .model import Ontology
from .structure import ancestors


def check(onto: Ontology) -> dict:
    if not onto.has_annotations:
        return {"decided": False, "reason": "KGX input does not carry the logical axioms",
                "unsatisfiable_classes": [], "inconsistent_individuals": []}
    outside = {k: v for k, v in onto.other_logical_axioms.items()}
    pairs = defaultdict(set)
    for ds in onto.disjoint_sets:
        for a in ds:
            pairs[a] |= ds - {a}
    anc_cache: dict[str, set[str]] = {}

    def up(c: str) -> set[str]:
        if c not in anc_cache:
            anc_cache[c] = {c} | ancestors(onto, c)
        return anc_cache[c]

    def clash(types: set[str]) -> tuple[str, str] | None:
        for t in sorted(types):
            for d in sorted(pairs.get(t, ())):
                if d in types:
                    return tuple(sorted((t, d)))
        return None

    dom = defaultdict(set); rng = defaultdict(set)
    for s_, p_, o_ in onto.relations:
        if p_ == "rdfs:domain": dom[s_].add(o_)
        elif p_ == "rdfs:range": rng[s_].add(o_)
    restr = defaultdict(list)
    for c, p_, d in onto.restrictions:
        restr[c].append((p_, d))

    def closure(cs: set[str]) -> set[str]:
        return set().union(*(up(c) for c in cs)) if cs else set()

    # C is unsatisfiable if its types (ancestors plus domains of its existential
    # restrictions, inherited) clash, or if a restriction's filler, together with
    # the property's range, is unsatisfiable. Iterate to a fixpoint.
    unsat_ids: set[str] = set()
    changed = True
    while changed:
        changed = False
        for cid in onto.classes:
            if cid in unsat_ids:
                continue
            types = up(cid)
            rs = [r for a in types for r in restr.get(a, ())]
            types = types | closure({x for p_, _ in rs for x in dom.get(p_, ())})
            bad = clash(types)
            if not bad:
                for p_, d in rs:
                    ft = closure({d} | rng.get(p_, set()))
                    if clash(ft) or ft & unsat_ids:
                        bad = (d, p_)
                        break
            if bad:
                unsat_ids.add(cid); changed = True
    unsat = [{"class": c, "label": onto.label(c)} for c in sorted(unsat_ids)]

    # individuals: asserted types plus domain/range of the property assertions
    types = defaultdict(set)
    for ind, cs in onto.class_assertions.items():
        types[ind] |= cs
    for s, p, o in onto.property_assertions:
        types[s] |= dom.get(p, set()); types[o] |= rng.get(p, set())
    bad = []
    for ind, cs in sorted(types.items()):
        cl = clash(closure(cs))
        if cl:
            bad.append({"individual": ind, "disjoint_pair": " / ".join(onto.label(x) for x in cl)})
    return {"decided": not outside,
            "reason": "" if not outside else "axioms outside the checked fragment: " +
                      ", ".join(f"{k} ({v})" for k, v in sorted(outside.items())),
            "disjointness_axioms": len(onto.disjoint_sets),
            "class_assertions": sum(len(v) for v in onto.class_assertions.values()),
            "unsatisfiable_classes": unsat, "inconsistent_individuals": bad}
