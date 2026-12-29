"""Command line entry point: ``ontofit audit`` and ``ontofit compare``."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

from . import coverage as cov
from .loaders import kgbioportal_stats, load
from .metadata import fair_checks
from .report import markdown, write_csv, write_json
from .structure import annotation_completeness, label_hygiene, namespace, structure_metrics


def _sha256(path: Path) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _inputs(source: str, onto, refs: list[Path], meta_file: Path | None, cache: Path) -> dict:
    """Checksums of every input, so a reader can confirm they audit the same files."""
    from .loaders import KGB_RELEASE
    files = {}
    src = Path(source)
    if src.is_file():
        files[src.name] = _sha256(src)
    else:
        folder = src if src.is_dir() else cache / "kgx" / str(source)
        for f in sorted(folder.glob("*.tsv")):
            files[f.name] = _sha256(f)
    # Text inputs are hashed with line endings normalised to LF, so a Windows checkout
    # (CRLF) gives the same checksum as the released files.
    from .published import content_sha256
    for r in refs:
        files[f"refs/{r.name}"] = content_sha256(r)
    if meta_file:
        files[f"meta/{meta_file.name}"] = content_sha256(meta_file)
    from . import __version__
    return {"ontofit_version": __version__, "kg_bioportal_release": None if src.is_file() else KGB_RELEASE,
            "sha256": files}


def _meta(source: str, meta_file: Path | None, cache: Path, onto=None) -> dict:
    """Metadata for the FAIR checks. Precedence: the ontology file's own header
    (OWL input), then KG-BioPortal's onto_stats.yaml (KGX input), then the
    BioPortal page fields in ``meta_file``. ``_source`` records where each came from."""
    meta: dict = {}
    srcs: dict = {}
    if onto is not None and onto.meta_complete:
        for k in ("version", "license"):
            meta[k] = onto.meta.get(k, "")  # a missing header field is a real absence
            srcs[k] = "ontology file header"
    src = Path(source)
    if not src.is_file():  # an acronym, or a KGX folder named after one
        acronym = src.name if src.is_dir() else str(source)
        try:
            st = kgbioportal_stats(acronym, cache)
            meta["version"] = st.get("version")
            meta["license"] = st.get("license", "")
            srcs["version"] = srcs["license"] = "KG-BioPortal onto_stats.yaml"
        except Exception as e:  # network or not listed
            print(f"warning: no KG-BioPortal stats for {source}: {e}")
    if meta_file:
        extra = yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {}
        for k, v in extra.items():
            if k in ("version", "license") and k in meta and meta[k] not in (None, ""):
                continue  # the ontology's own declaration wins over the page
            meta[k] = v
            srcs[k] = f"{meta_file.name} (BioPortal page)"
    meta["_source"] = srcs
    return meta


def run_audit(source: str, refs: list[Path], out: Path, meta_file: Path | None = None,
              cache: Path = Path(".cache")) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    onto = load(source, cache)
    s = structure_metrics(onto)
    hyg = label_hygiene(onto)
    ann = annotation_completeness(onto)
    native = Counter(namespace(c) for c in onto.classes).most_common(1)
    meta = _meta(source, meta_file, cache, onto)
    fair = fair_checks(meta, native[0][0] if native else None)
    for f in fair:
        f["source"] = meta["_source"].get(f["check"], "computed" if f["check"] in ("persistent_iris", "recent_update") else "")
    from .consistency import check as consistency_check
    logic = consistency_check(onto)
    covs = {}
    for ref in refs:
        rows = cov.coverage(onto, cov.load_reference(ref))
        write_csv(rows, out / f"coverage_{ref.stem}.csv")
        covs[ref.stem] = (cov.summarise(rows), rows)
    summary = {"ontology": onto.name, "source": onto.source, "structure": s, "labels": hyg,
               "annotations": ann, "fair": fair, "logic": logic,
               "inputs": _inputs(source, onto, refs, meta_file, cache),
               "coverage": {k: v[0] for k, v in covs.items()}}
    write_json(summary, out / "summary.json")
    write_csv(s["hollow_categories"], out / "hollow_categories.csv")
    write_csv(s["top_branches"], out / "top_branches.csv")
    (out / "report.md").write_text(markdown(onto.name, s, hyg, ann, fair, covs, logic), encoding="utf-8")
    return summary


def run_compare(sources: list[str], refs: list[Path], out: Path, cache: Path = Path(".cache")) -> list[dict]:
    rows = []
    for src in sources:
        try:
            summ = run_audit(src, refs, out / Path(src).name, cache=cache)
        except Exception as e:
            print(f"skip {src}: {e}")
            continue
        s = summ["structure"]
        row = {"ontology": summ["ontology"], "classes": s["classes"], "roots": len(s["roots"]),
               "orphans": s["orphans"], "max_depth": s["max_depth"], "mean_depth": s["mean_depth"],
               "leaf_share": s["leaf_share"], "mean_children_nonleaf": s["mean_children_nonleaf"],
               "single_child": s["single_child_classes"], "multi_parent": s["multi_parent_classes"],
               "properties": s["properties"], "class_relations": s["class_relations"],
               "hollow_categories": len(s["hollow_categories"]),
               "duplicate_labels": summ["labels"]["duplicate_labels"],
               "license": next((f["value"] for f in summ["fair"] if f["check"] == "license"), "")}
        for k, v in summ["coverage"].items():
            row[f"coverage_{k}"] = v["coverage"]
        rows.append(row)
    write_csv(rows, out / "comparison.csv")
    return rows


# Medical blue theme for the app; kept in step with .streamlit/config.toml.
THEME = {
    "base": "light", "primaryColor": "#1F6FB2", "backgroundColor": "#FFFFFF",
    "secondaryBackgroundColor": "#EEF4FA", "textColor": "#17324D", "linkColor": "#1F6FB2",
    "sidebar.backgroundColor": "#E6F0FA", "sidebar.secondaryBackgroundColor": "#FFFFFF",
}


def run_gui(refs_dir: Path | None = None, port: int | None = None) -> int:
    """Start the Streamlit app (needs the ``gui`` extra)."""
    try:
        import streamlit  # noqa: F401
    except ImportError:
        print('The GUI needs Streamlit. Install it with:  pip install -e ".[gui]"', file=sys.stderr)
        return 1
    env = dict(os.environ)
    refs_dir = refs_dir or (Path.cwd() / "refs" if (Path.cwd() / "refs").is_dir() else None)
    if refs_dir:
        env["ONTOFIT_REFS"] = str(Path(refs_dir).resolve())
    cmd = [sys.executable, "-m", "streamlit", "run", str(Path(__file__).with_name("gui.py")),
           "--client.toolbarMode", "minimal", "--browser.gatherUsageStats", "false",
           "--server.showEmailPrompt", "false"]
    for key, value in THEME.items():
        cmd += [f"--theme.{key}", value]
    if port:
        cmd += ["--server.port", str(port)]
    return subprocess.call(cmd, env=env)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(prog="ontofit", description="Fitness-for-use audit of biomedical ontologies")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="audit one ontology")
    a.add_argument("source", help="KG-BioPortal acronym, KGX folder, or OWL file")
    a.add_argument("--refs", nargs="*", type=Path, default=[], help="reference concept CSVs")
    a.add_argument("--meta", type=Path, help="YAML with extra metadata (status, released, publication...)")
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--cache", type=Path, default=Path(".cache"))
    c = sub.add_parser("compare", help="audit several ontologies and tabulate")
    c.add_argument("sources", nargs="+")
    c.add_argument("--refs", nargs="*", type=Path, default=[])
    c.add_argument("--out", type=Path, required=True)
    c.add_argument("--cache", type=Path, default=Path(".cache"))
    g = sub.add_parser("gui", help="open the point-and-click app in your browser (needs the gui extra)")
    g.add_argument("--refs-dir", type=Path, help="folder of reference CSVs (default: ./refs if present)")
    g.add_argument("--port", type=int, help="port for the app (default 8501)")
    args = ap.parse_args(argv)
    if args.cmd == "gui":
        sys.exit(run_gui(args.refs_dir, args.port))
    if args.cmd == "audit":
        s = run_audit(args.source, args.refs, args.out, args.meta, args.cache)
        print(f"{s['ontology']}: {s['structure']['classes']} classes; report at {args.out / 'report.md'}")
    else:
        rows = run_compare(args.sources, args.refs, args.out, args.cache)
        print(f"compared {len(rows)} ontologies; table at {args.out / 'comparison.csv'}")


if __name__ == "__main__":
    main()
