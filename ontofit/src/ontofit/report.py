"""Write audit results as JSON, CSV and a Markdown report."""
from __future__ import annotations

import csv
import json
from pathlib import Path


def write_csv(rows: list[dict], path: Path) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def write_json(obj, path: Path) -> None:
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, default=str), encoding="utf-8")


def _pct(x) -> str:
    return "n/a" if x is None else f"{x * 100:.1f}%"


def markdown(name: str, s: dict, hyg: dict, ann: dict | None, fair: list[dict],
             cov: dict[str, tuple[dict, list[dict]]], logic: dict | None = None) -> str:
    L = [f"# Fitness-for-use audit: {name}", ""]
    L += ["## Metadata (FAIR- and OBO Foundry-oriented)", "",
          "| Check | FAIR | OBO Foundry | Result | Value | Source |", "|---|---|---|---|---|---|"]
    for f in fair:
        L.append(f"| {f['question']} | {f['principle']} | {f.get('obo', '')} | {f['result']} | {f['value']} | {f.get('source', '')} |")
    passed = sum(f["result"] == "pass" for f in fair)
    L += ["", f"Passed {passed} of {len(fair)} checks "
          f"({sum(f['result'] == 'unknown' for f in fair)} could not be assessed from the input)."]
    if logic is not None:
        L += ["", "## Logical consistency (told-axiom check)", ""]
        if not logic.get("decided"):
            L.append(f"Not decided: {logic.get('reason')}. Use a DL reasoner (HermiT, ELK).")
        else:
            L += [f"- Disjointness axioms: {logic['disjointness_axioms']}; class assertions: {logic['class_assertions']}",
                  f"- Unsatisfiable classes: {len(logic['unsatisfiable_classes'])}",
                  f"- Individuals typed under disjoint classes (ontology inconsistent): {len(logic['inconsistent_individuals'])}"]
            for b in logic["inconsistent_individuals"]:
                L.append(f"  - `{b['individual']}`: {b['disjoint_pair']}")
    L += ["", "## Structure", "",
          f"- Classes: {s['classes']} ({s['deprecated']} deprecated); subclass links: {s['subclass_links']}",
          f"- Roots: " + "; ".join(f"{r['label']} ({r['children']} children)" for r in s["roots"]),
          f"- Orphan classes (no parent, no child): {s['orphans']}",
          f"- Depth: max {s['max_depth']}, mean {s['mean_depth']}, median {s['median_depth']}",
          f"- Leaves: {s['leaves']} ({_pct(s['leaf_share'])}); mean children of non-leaf classes: {s['mean_children_nonleaf']}",
          f"- Single-child classes: {s['single_child_classes']}; classes with >25 children: {s['classes_over_25_children']}",
          f"- Multi-parent classes: {s['multi_parent_classes']}; cycles: {s['cycles']}",
          f"- Properties: {s['properties']}; class-to-class relations beyond subclass: {s['class_relations']} "
          f"(classes involved: {s['classes_in_relations']})",
          "", "Namespaces of classes:", ""]
    for ns, n in s["namespaces"].items():
        L.append(f"- `{ns}`: {n}")
    L += ["", "### Top-level branches", "", "| Branch | Under | Descendants | Leaf share | Max depth |", "|---|---|---|---|---|"]
    for b in s["top_branches"]:
        L.append(f"| {b['label']} | {b['root']} | {b['descendants']} | {_pct(b['leaf_share'])} | {b['max_depth']} |")
    L += ["", f"### Hollow categories (leaf classes near the top whose sibling categories have content): {len(s['hollow_categories'])}", ""]
    for p in s["hollow_categories"]:
        L.append(f"- depth {p['depth']}: **{p['label']}** (under {p['parent']})")
    L += ["", "## Labels", "",
          f"- Missing labels: {hyg['missing_label']}; duplicate labels: {hyg['duplicate_labels']}",
          f"- Casing: {hyg['casing']}"]
    for k, v in hyg["style_issues"].items():
        if v["count"]:
            L.append(f"- {k.replace('_', ' ')}: {v['count']} (e.g. {', '.join(v['examples'][:4])})")
    if hyg["duplicate_examples"]:
        L.append(f"- Duplicate examples: {hyg['duplicate_examples'][:5]}")
    L += ["", "## Annotations", ""]
    if ann is None:
        L.append("Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.")
    else:
        L += [f"- Classes: {ann['classes']}; named individuals: {ann['individuals']} "
              f"({ann['punned_individuals']} reuse a class IRI)",
              f"- With definition: {_pct(ann['with_definition'])}",
              f"- With synonym: {_pct(ann['with_synonym'])} "
              f"(with a synonym that differs from the label: {_pct(ann['with_distinct_synonym'])})",
              f"- With standard cross-reference (hasDbXref, SKOS match): {_pct(ann['with_xref'])}",
              f"- With a source reference in a custom annotation: {_pct(ann['with_source_reference'])}",
              f"- Source reference targets: {ann['reference_targets']}"]
    for ref, (summ, rows) in cov.items():
        L += ["", f"## Coverage: {ref}", "",
              f"Candidate coverage {summ['covered']}/{summ['concepts']} ({_pct(summ['coverage'])}) "
              f"before manual adjudication. Tiers: {summ['tiers']}.",
              f"Of the covered concepts, {summ['covered_but_leaf']} map to leaf classes and "
              f"{summ['covered_in_relations']} take part in a class relation; "
              f"{summ.get('covered_ambiguous', 0)} had more than one candidate class (see other_candidates in the CSV).", "",
              "| Category | Covered | Total | Coverage |", "|---|---|---|---|"]
        for c, v in summ["by_category"].items():
            L.append(f"| {c} | {v['covered']} | {v['total']} | {_pct(v['coverage'])} |")
        L += ["", "| Concept | Tier | Matched class | Leaf |", "|---|---|---|---|"]
        for r in rows:
            L.append(f"| {r['concept']} | {r['tier']} | {r['class_label'] if r['tier'] != 'none' else ''} | "
                     f"{'' if r['tier'] == 'none' else ('yes' if r['is_leaf'] else 'no')} |")
    return "\n".join(L) + "\n"
