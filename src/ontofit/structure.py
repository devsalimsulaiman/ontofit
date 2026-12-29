"""Structural and label-hygiene metrics for an ontology's class hierarchy."""
from __future__ import annotations

import re
import statistics
from collections import Counter, defaultdict

from .model import Ontology


def _depths(onto: Ontology) -> dict[str, int]:
    """Longest path from a root to each class (cycle-safe)."""
    depth: dict[str, int] = {}
    visiting: set[str] = set()

    def d(c: str) -> int:
        if c in depth:
            return depth[c]
        if c in visiting:  # cycle: cut it
            return 0
        visiting.add(c)
        ps = [p for p in onto.parents.get(c, ()) if p in onto.classes]
        val = 0 if not ps else 1 + max(d(p) for p in ps)
        visiting.discard(c)
        depth[c] = val
        return val

    for c in onto.classes:
        d(c)
    return depth


def find_cycles(onto: Ontology) -> list[list[str]]:
    color: dict[str, int] = {}
    cycles: list[list[str]] = []
    stack: list[str] = []

    def visit(c: str) -> None:
        color[c] = 1
        stack.append(c)
        for p in onto.parents.get(c, ()):
            if color.get(p) == 1:
                cycles.append(stack[stack.index(p):] + [p])
            elif p not in color:
                visit(p)
        stack.pop()
        color[c] = 2

    for c in onto.classes:
        if c not in color:
            visit(c)
    return cycles


def descendants(onto: Ontology, cid: str, children=None) -> set[str]:
    children = children or onto.children()
    seen: set[str] = set()
    todo = [cid]
    while todo:
        for ch in children.get(todo.pop(), ()):
            if ch not in seen:
                seen.add(ch)
                todo.append(ch)
    return seen


def ancestors(onto: Ontology, cid: str) -> set[str]:
    seen: set[str] = set()
    todo = [cid]
    while todo:
        for p in onto.parents.get(todo.pop(), ()):
            if p not in seen:
                seen.add(p)
                todo.append(p)
    return seen


def namespace(cid: str) -> str:
    if "#" in cid:
        return cid.split("#", 1)[0] + "#"
    m = re.match(r"(https?://.*/)", cid)
    return m.group(1) if m else cid.split(":", 1)[0] + ":"


def structure_metrics(onto: Ontology, placeholder_max_depth: int = 3) -> dict:
    classes = [c.id for c in onto.active_classes()]
    ch = onto.children()
    depth = _depths(onto)
    in_hier = {c for c in classes if onto.parents.get(c) or ch.get(c)}
    roots = [c for c in classes if not onto.parents.get(c) and ch.get(c)]
    orphans = [c for c in classes if c not in in_hier]
    leaves = [c for c in in_hier if not ch.get(c)]
    nonleaf_branching = [len(ch[c]) for c in in_hier if ch.get(c)]
    multi_parent = [c for c in classes if len(onto.parents.get(c, ())) > 1]
    single_child = [c for c in in_hier if len(ch.get(c, ())) == 1]
    wide = [c for c in in_hier if len(ch.get(c, ())) > 25]
    ds = [depth[c] for c in in_hier]

    # Top-level branches: children of the root(s) with the most descendants.
    branches = []
    for r in roots:
        for b in ch.get(r, ()):
            desc = descendants(onto, b, ch)
            lv = [x for x in desc if not ch.get(x)]
            branches.append({
                "id": b, "label": onto.label(b), "root": onto.label(r),
                "descendants": len(desc),
                "leaf_share": round(len(lv) / len(desc), 3) if desc else None,
                "max_depth": max((depth[x] for x in desc), default=depth[b]),
            })
    branches.sort(key=lambda x: (-x["descendants"], x["label"], x["root"], x["id"]))  # stable across runs

    # Hollow categories: a leaf near the top whose siblings are themselves
    # categories (have children). It looks declared but never filled. Leaves
    # in flat lists (all siblings are leaves) are not flagged.
    def hollow(c: str) -> bool:
        if not 0 < depth[c] <= placeholder_max_depth:
            return False
        sibs = {s for p in onto.parents.get(c, ()) for s in ch.get(p, ()) if s != c}
        return any(ch.get(s) for s in sibs)

    placeholders = sorted(
        ({"id": c, "label": onto.label(c), "depth": depth[c],
          "parent": ", ".join(sorted(onto.label(p) for p in onto.parents.get(c, ())))}
         for c in leaves if hollow(c)),
        key=lambda x: (x["depth"], x["parent"], x["label"], x["id"]))

    ns = Counter(namespace(c) for c in classes)
    rel_preds = Counter(p for _, p, _ in onto.relations if p not in ("rdfs:domain", "rdfs:range"))
    return {
        "classes": len(classes),
        "deprecated": sum(1 for c in onto.classes.values() if c.deprecated),
        "subclass_links": sum(len(v) for v in onto.parents.values()),
        "roots": [{"id": r, "label": onto.label(r), "children": len(ch[r])} for r in roots],
        "orphans": len(orphans),
        "orphan_examples": [onto.label(c) for c in orphans[:20]],
        "leaves": len(leaves),
        "leaf_share": round(len(leaves) / len(in_hier), 3) if in_hier else None,
        "max_depth": max(ds, default=0),
        "mean_depth": round(statistics.mean(ds), 2) if ds else 0,
        "median_depth": statistics.median(ds) if ds else 0,
        "depth_histogram": dict(sorted(Counter(ds).items())),
        "mean_children_nonleaf": round(statistics.mean(nonleaf_branching), 2) if nonleaf_branching else 0,
        "single_child_classes": len(single_child),
        "classes_over_25_children": len(wide),
        "multi_parent_classes": len(multi_parent),
        "cycles": len(find_cycles(onto)),
        "namespaces": dict(ns.most_common()),
        "properties": len(onto.properties),
        "property_labels": sorted(v or k for k, v in onto.properties.items()),
        "class_relations": sum(rel_preds.values()),
        "class_relation_predicates": dict(rel_preds.most_common()),
        "classes_in_relations": len({x for s, p, o in onto.relations
                                     if p not in ("rdfs:domain", "rdfs:range")
                                     for x in (s, o) if x in onto.classes}),
        "top_branches": branches,
        "hollow_categories": placeholders,
    }


_STYLE = {
    "underscore": re.compile(r"_"),
    "non_ascii_punct": re.compile(r"[　-〿＀-￯]"),
    "leading_trailing_space": re.compile(r"^\s|\s$"),
    "double_space": re.compile(r"\s{2,}"),
}


def label_hygiene(onto: Ontology) -> dict:
    cl = onto.active_classes()
    missing = [c.id for c in cl if not c.label]
    by_norm = defaultdict(list)
    for c in cl:
        if c.label:
            by_norm[re.sub(r"[\s_\-]+", " ", c.label.lower()).strip()].append(c.label)
    dups = {k: v for k, v in by_norm.items() if len(v) > 1}
    style = {k: [c.label for c in cl if c.label and rx.search(c.label)] for k, rx in _STYLE.items()}
    case = Counter()
    for c in cl:
        words = [w for w in re.split(r"[\s_]+", c.label) if w.isalpha() and len(w) > 3]
        if len(words) >= 2:
            if all(w[0].isupper() for w in words):
                case["Title Case"] += 1
            elif all(w.islower() for w in words[1:]):
                case["Sentence case"] += 1
            else:
                case["mixed"] += 1
    return {
        "missing_label": len(missing),
        "duplicate_labels": len(dups),
        "duplicate_examples": list(dups.values())[:15],
        "style_issues": {k: {"count": len(v), "examples": v[:8]} for k, v in style.items()},
        "casing": dict(case),
    }


def annotation_completeness(onto: Ontology) -> dict | None:
    if not onto.has_annotations:
        return None
    cl = onto.active_classes()
    n = len(cl) or 1
    return {
        "classes": len(cl),
        "individuals": onto.individuals,
        "punned_individuals": onto.punned_individuals,
        "with_definition": round(sum(1 for c in cl if c.definitions) / n, 3),
        "with_synonym": round(sum(1 for c in cl if c.synonyms) / n, 3),
        # A synonym that only repeats the label adds nothing for matching.
        "with_distinct_synonym": round(sum(
            1 for c in cl if any(s.strip().lower() != c.label.strip().lower() for s in c.synonyms)) / n, 3),
        "with_xref": round(sum(1 for c in cl if c.xrefs) / n, 3),
        "with_source_reference": round(sum(1 for c in cl if c.references) / n, 3),
        "reference_targets": dict(Counter(
            namespace(r) if r.startswith("http") else "free text" for c in cl for r in c.references).most_common(8)),
    }
