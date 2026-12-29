"""Match a reference concept list (clinical variables, guideline concepts)
against an ontology's labels and synonyms.

Every match is a *candidate*: the output carries an empty ``verdict`` column
so that two reviewers can adjudicate it before numbers go into a paper.
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path

from rapidfuzz import fuzz, process

from .model import Ontology
from .structure import descendants

# Words that carry no meaning for matching a clinical variable to a class label.
STOP = {"measurement", "measure", "test", "level", "levels", "serum", "plasma", "blood",
        "value", "the", "of", "in", "a", "an", "and", "for", "procedure", "determination",
        "concentration", "assay", "count", "total"}
ABBREV = {
    "map": "mean arterial pressure", "sbp": "systolic blood pressure",
    "dbp": "diastolic blood pressure", "hr": "heart rate", "rr": "respiratory rate",
    "gcs": "glasgow coma scale", "wbc": "white blood cell", "pct": "procalcitonin",
    "crp": "c reactive protein", "inr": "international normalized ratio",
    "bun": "blood urea nitrogen", "pao2": "arterial oxygen partial pressure",
    "fio2": "fraction of inspired oxygen", "spo2": "oxygen saturation",
    "peep": "positive end expiratory pressure", "sofa": "sequential organ failure assessment",
    "qsofa": "quick sequential organ failure assessment", "ards": "acute respiratory distress syndrome",
    "aki": "acute kidney injury", "dic": "disseminated intravascular coagulation",
    "mods": "multiple organ dysfunction syndrome", "icu": "intensive care unit",
    "rrt": "renal replacement therapy", "ecmo": "extracorporeal membrane oxygenation",
    "ast": "aspartate aminotransferase", "alt": "alanine aminotransferase",
}
TIER_ORDER = ["exact", "core", "fuzzy", "related", "none"]
COVERED = {"exact", "core", "fuzzy"}


def norm(s: str) -> str:
    s = s.lower().replace("_", " ")
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def core(s: str) -> str:
    toks = [ABBREV.get(t, t) for t in norm(s).split()]
    toks = " ".join(toks).split()
    return " ".join(t for t in toks if t not in STOP)


@dataclass
class RefConcept:
    concept_id: str
    label: str
    synonyms: list[str]
    category: str
    source: str
    role: str = ""


def load_reference(path: Path) -> list[RefConcept]:
    out = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            out.append(RefConcept(
                concept_id=r["concept_id"], label=r["label"],
                synonyms=[s.strip() for s in r.get("synonyms", "").split("|") if s.strip()],
                category=r.get("category", ""), source=r.get("source", ""),
                role=r.get("role", "")))
    return out


class Matcher:
    def __init__(self, onto: Ontology, fuzzy_cutoff: float = 93, related_cutoff: float = 90):
        self.onto = onto
        self.fuzzy_cutoff = fuzzy_cutoff
        self.related_cutoff = related_cutoff
        self.children = onto.children()
        self.terms: list[tuple[str, str, str]] = []  # (class id, surface term, kind)
        for c in onto.active_classes():
            for t in [c.label] + c.synonyms:
                if t:
                    self.terms.append((c.id, t, "label" if t == c.label else "synonym"))
        # Every class that carries a normalised term is kept. Primary choice, stated
        # in the paper: a class whose *label* has the term beats one where it is
        # only a synonym; ties are broken by class IRI so every run agrees. The others are reported
        # as alternative candidates and the row is flagged as ambiguous.
        self.exact: dict[str, list[str]] = {}
        self.core: dict[str, list[str]] = {}
        rank: dict[tuple[str, str], int] = {}
        for cid, t, kind in self.terms:
            for table, key in ((self.exact, norm(t)), (self.core, core(t))):
                if not key:
                    continue
                lst = table.setdefault(key, [])
                r = 0 if kind == "label" else 1
                if cid not in lst:
                    lst.append(cid)
                    rank[(id(table), key, cid)] = r
                else:
                    rank[(id(table), key, cid)] = min(r, rank[(id(table), key, cid)])
        for table in (self.exact, self.core):
            for key, lst in table.items():
                lst.sort(key=lambda c, k=key, t=table: (rank[(id(t), k, c)], c))  # label first, then IRI
        self.core_keys = list(self.core)
        self.in_relation = {x for s, p, o in onto.relations
                            if p not in ("rdfs:domain", "rdfs:range") for x in (s, o)}

    def _profile(self, cid: str) -> dict:
        desc = descendants(self.onto, cid, self.children)
        return {"class_id": cid, "class_label": self.onto.label(cid),
                "descendants": len(desc), "is_leaf": not desc,
                "in_relations": cid in self.in_relation}

    def alternatives(self, rc: RefConcept, k: int = 3) -> str:
        """Top label suggestions for a reviewer, whatever the tier."""
        q = core(rc.label) or norm(rc.label)
        hits = process.extract(q, self.core_keys, scorer=fuzz.WRatio, limit=k)
        return " | ".join(f"{self.onto.label(self.core[h[0]][0])} ({h[1]:.0f})" for h in hits)

    def _hit(self, tier: str, score, surface: str, cands: list[str]) -> dict:
        others = cands[1:]
        return {"tier": tier, "score": score, "matched_on": surface, **self._profile(cands[0]),
                "n_candidates": len(cands), "ambiguous": len(cands) > 1,
                "other_candidates": " | ".join(f"{self.onto.label(c)} <{c}>" for c in others)}

    def match(self, rc: RefConcept) -> dict:
        surfaces = [rc.label] + rc.synonyms
        for s in surfaces:
            if norm(s) in self.exact:
                return self._hit("exact", 100, s, self.exact[norm(s)])
        for s in surfaces:
            k = core(s)
            if k and k in self.core:
                return self._hit("core", 100, s, self.core[k])
        best = None
        for s in surfaces:
            k = core(s)
            if not k or len(k) < 4:
                continue
            # Fuzzy = spelling or word-order variants only: same number of words.
            n = len(k.split())
            cands = [c for c in self.core_keys if len(c.split()) == n]
            hit = process.extractOne(k, cands, scorer=fuzz.token_sort_ratio) if cands else None
            if hit and (best is None or hit[1] > best[1]):
                best = (s, hit[1], hit[0])
        if best and best[1] >= self.fuzzy_cutoff:
            return self._hit("fuzzy", round(best[1], 1), best[0], self.core[best[2]])
        # Related: the concept's words all appear inside a longer class label,
        # e.g. "qSOFA plus PCT" for qSOFA. Reported, not counted as coverage.
        rel = None
        for s in surfaces:
            k = core(s)
            if not k or len(k) < 3:
                continue
            for key, sc, _ in process.extract(k, self.core_keys, scorer=fuzz.token_set_ratio, limit=5):
                if sc >= self.related_cutoff and set(k.split()) <= set(key.split()):
                    if rel is None or sc > rel[1]:
                        rel = (s, sc, key)
        if rel:
            return self._hit("related", round(rel[1], 1), rel[0], self.core[rel[2]])
        return {"tier": "none", "score": round(best[1], 1) if best else 0, "matched_on": "",
                "class_id": "", "class_label": self.onto.label(self.core[best[2]][0]) if best else "",
                "descendants": "", "is_leaf": "", "in_relations": "",
                "n_candidates": 0, "ambiguous": False, "other_candidates": ""}


def coverage(onto: Ontology, refs: list[RefConcept], **kw) -> list[dict]:
    m = Matcher(onto, **kw)
    rows = []
    for rc in refs:
        r = m.match(rc)
        rows.append({"concept_id": rc.concept_id, "concept": rc.label, "category": rc.category,
                     "role": rc.role, "source": rc.source, **r,
                     "suggestions": m.alternatives(rc), "verdict": "", "reviewer_note": ""})
    return rows


def summarise(rows: list[dict]) -> dict:
    n = len(rows)
    tiers = {t: sum(1 for r in rows if r["tier"] == t) for t in TIER_ORDER}
    covered = [r for r in rows if r["tier"] in COVERED]
    by_cat: dict[str, list[int]] = {}
    for r in rows:
        c = by_cat.setdefault(r["category"] or "uncategorised", [0, 0])
        c[1] += 1
        c[0] += r["tier"] in COVERED
    return {
        "concepts": n,
        "tiers": tiers,
        "covered": len(covered),
        "coverage": round(len(covered) / n, 3) if n else None,
        "covered_but_leaf": sum(1 for r in covered if r["is_leaf"] is True),
        "covered_in_relations": sum(1 for r in covered if r["in_relations"] is True),
        "covered_ambiguous": sum(1 for r in covered if r.get("ambiguous") is True),
        "by_category": {k: {"covered": v[0], "total": v[1], "coverage": round(v[0] / v[1], 3)}
                        for k, v in sorted(by_cat.items())},
    }
