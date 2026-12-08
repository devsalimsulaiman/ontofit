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


def _meta(source: str, meta_file: Path | None, cache: Path) -> dict:
    meta: dict = {}
    if not Path(source).exists():
        try:
            st = kgbioportal_stats(source, cache)
            meta["version"] = st.get("version")
            meta["license"] = st.get("license", "")
        except Exception as e:  # network or not listed
            print(f"warning: no KG-BioPortal stats for {source}: {e}")
    if meta_file:
        meta.update(yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {})
    return meta


def run_audit(source: str, refs: list[Path], out: Path, meta_file: Path | None = None,
              cache: Path = Path(".cache")) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    onto = load(source, cache)
    s = structure_metrics(onto)
    hyg = label_hygiene(onto)
    ann = annotation_completeness(onto)
    native = Counter(namespace(c) for c in onto.classes).most_common(1)
    fair = fair_checks(_meta(source, meta_file, cache), native[0][0] if native else None)
    covs = {}
    for ref in refs:
        rows = cov.coverage(onto, cov.load_reference(ref))
        write_csv(rows, out / f"coverage_{ref.stem}.csv")
        covs[ref.stem] = (cov.summarise(rows), rows)
    summary = {"ontology": onto.name, "source": onto.source, "structure": s, "labels": hyg,
               "annotations": ann, "fair": fair,
               "coverage": {k: v[0] for k, v in covs.items()}}
    write_json(summary, out / "summary.json")
    write_csv(s["hollow_categories"], out / "hollow_categories.csv")
    write_csv(s["top_branches"], out / "top_branches.csv")
    (out / "report.md").write_text(markdown(onto.name, s, hyg, ann, fair, covs), encoding="utf-8")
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
           "--client.toolbarMode", "minimal", "--browser.gatherUsageStats", "false"]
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
