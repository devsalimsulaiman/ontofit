"""FAIR-oriented metadata checks.

Input is a flat dict, typically the KG-BioPortal ``onto_stats.yaml`` entry
merged with fields from the BioPortal page or API (status, released,
homepage, publication, contact). Each check is pass / fail / unknown so that
missing input is never scored as a failure.
"""
from __future__ import annotations

from datetime import date

CHECKS = [
    # (key, FAIR principle, question)
    ("license", "R1.1", "Is a usage license declared?"),
    ("version", "F2/R1", "Is a version declared?"),
    ("status", "R1", "Is the release status production rather than alpha/beta?"),
    ("publication", "R1.2", "Is there a publication describing the ontology?"),
    ("homepage", "F2", "Is there a homepage or repository?"),
    ("contact", "R1", "Is a contact listed?"),
    ("persistent_iris", "F1", "Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)?"),
    ("recent_update", "R1", "Has it been updated in the last 24 months?"),
]

PERSISTENT_HOSTS = ("purl.obolibrary.org", "purl.org", "w3id.org", "purl.bioontology.org", "identifiers.org")


def fair_checks(meta: dict, native_namespace: str | None = None, today: date | None = None) -> list[dict]:
    today = today or date.today()
    out = []
    for key, principle, question in CHECKS:
        val = meta.get(key)
        if key == "persistent_iris":
            if native_namespace is None:
                res = "unknown"
            else:
                res = "pass" if any(h in native_namespace for h in PERSISTENT_HOSTS) else "fail"
                val = native_namespace
        elif key == "status":
            if not val:
                res = "unknown"
            else:
                res = "fail" if str(val).lower() in ("alpha", "beta", "retired") else "pass"
        elif key == "recent_update":
            rel = meta.get("released")
            if not rel:
                res = "unknown"
            else:
                d = rel if isinstance(rel, date) else date.fromisoformat(str(rel)[:10])
                months = (today.year - d.year) * 12 + today.month - d.month
                res = "pass" if months <= 24 else "fail"
                val = f"{d.isoformat()} ({months} months ago)"
        else:
            if val is None:
                res = "unknown"
            else:
                res = "pass" if str(val).strip() else "fail"
        out.append({"check": key, "principle": principle, "question": question,
                    "value": "" if val is None else str(val), "result": res})
    return out
