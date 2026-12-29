"""Streamlit front end for ontofit.

Start it with ``ontofit gui`` (or ``streamlit run src/ontofit/gui.py``). Needs the
``gui`` extra: ``pip install -e ".[gui]"``.

The page wraps :func:`ontofit.cli.run_audit`: upload an ontology (OWL file or KGX
build) or name a BioPortal acronym, pick reference concept lists, run, then browse
coverage, structure, metadata and the Markdown report, and download the outputs.
"""
from __future__ import annotations

import html
import json
import os
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from ontofit import __version__
from ontofit.cli import run_audit
from ontofit.coverage import COVERED, TIER_ORDER
from ontofit.loaders import UnknownOntology
from ontofit.published import SOURCE_NOTE, matched_on, reviewed_for
from ontofit.upload import OWL_SUFFIXES, UploadError, materialise, zip_folder

# Display names for the bundled reference lists, labelled by their role in the paper:
# primary test (the editions current when SEPON was released), currency test (the newest
# editions) and ICU data (variables of a MIMIC-IV sepsis cohort). The two primary lists live
# in refs/archive/, where the paper's scripts and checksums expect them.
REF_NAMES = {
    "sepsis3_definition_sofa1996": "Primary: Sepsis-3 with SOFA 1996 (Singer 2016; Vincent 1996)",
    "ssc2021_concepts": "Primary: Surviving Sepsis Campaign 2021 (Evans et al.)",
    "mimic_sepsis_variables": "Primary and currency: MIMIC-Sepsis variables (Huang et al. 2025)",
    "sepsis3_definition": "Currency: Sepsis-3 with SOFA-2 (Ranzani et al. 2025)",
    "ssc2026_concepts": "Currency: Surviving Sepsis Campaign 2026 (Prescott et al.)",
}
ROLE_HELP = {
    "Primary": "The editions that were current when SEPON was released (May 2024): the paper's main test.",
    "Currency": "The newest editions, to show how current the ontology is.",
    "Primary and currency": "ICU data: variables recorded for a sepsis cohort in the MIMIC-IV intensive "
                            "care database. The paper uses this list in both tests.",
}
OWL_TYPES = sorted(s.lstrip(".") for s in OWL_SUFFIXES)
ASSETS = Path(__file__).with_name("assets")
EXAMPLE_META = ASSETS / "metadata_example.yaml"
BLUE = "#1F6FB2"
# The sidebar colour also lives in the theme (.streamlit/config.toml, `ontofit gui`);
# this CSS keeps it when the app is started some other way.
CSS = """
<style>
[data-testid="stSidebar"] { background-color: #E6F0FA; border-right: 1px solid #C9DCF0; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: #17456E; }
div[role="dialog"] [data-testid="stAlert"] p { font-size: 1.05rem; }
.ontofit-busy { position: fixed; inset: 0; z-index: 999999; display: flex; align-items: center;
  justify-content: center; background: rgba(23, 50, 77, 0.45); backdrop-filter: blur(2px); }
.ontofit-busy-card { background: #FFFFFF; border-top: 6px solid #1F6FB2; border-radius: 14px;
  box-shadow: 0 12px 40px rgba(23, 50, 77, 0.35); padding: 2.4rem 3rem; max-width: 560px; width: 90%;
  text-align: center; }
.ontofit-busy-spinner { width: 84px; height: 84px; margin: 0 auto 1.4rem; border-radius: 50%;
  border: 9px solid #D6E6F5; border-top-color: #1F6FB2; animation: ontofit-spin 0.9s linear infinite; }
.ontofit-busy-title { font-size: 2rem; font-weight: 700; color: #17456E; margin-bottom: 0.4rem; }
.ontofit-busy-what { font-size: 1.1rem; font-weight: 600; color: #1F6FB2; margin-bottom: 0.9rem;
  word-break: break-all; }
.ontofit-busy-note { font-size: 0.95rem; color: #3C5A78; line-height: 1.45; }
@keyframes ontofit-spin { to { transform: rotate(360deg); } }
</style>
"""


def refs_dir() -> Path | None:
    """Bundled reference lists: $ONTOFIT_REFS, else refs/ in the source checkout."""
    env = os.environ.get("ONTOFIT_REFS")
    for cand in ([Path(env)] if env else []) + [Path(__file__).resolve().parents[2] / "refs"]:
        if cand.is_dir():
            return cand
    return None


def bundled_refs() -> dict[str, Path]:
    """Lists in refs/ and refs/archive/, in the paper's order (known lists first)."""
    d = refs_dir()
    if not d:
        return {}
    found = {p.stem: p for p in sorted(d.glob("*.csv")) + sorted((d / "archive").glob("*.csv"))}
    order = list(REF_NAMES) + sorted(set(found) - set(REF_NAMES))
    return {stem: found[stem] for stem in order if stem in found}


def ref_title(stem: str) -> str:
    return REF_NAMES.get(stem, stem)


def _pct(k: int, n: int) -> str:
    return f"{k} ({k / n * 100:.0f}%)" if n else str(k)


def coverage_table(summary: dict, reviewed: dict | None = None) -> pd.DataFrame:
    """One row per reference list, in the paper's words: Present (tool) is the tool's lexical
    match; Suitable after review is the published two-reviewer figure, where one applies."""
    reviewed = reviewed or {}
    rows = []
    for stem, c in summary["coverage"].items():
        row = {"reference list": ref_title(stem), "concepts": c["concepts"],
               "present (tool)": _pct(c["covered"], c["concepts"])}
        if reviewed:
            r = reviewed.get(stem)
            row["suitable after review (paper)"] = (f"{r[0]} ({r[0] / r[1] * 100:.0f}%; {r[2]}–{r[3]})"
                                                    if r else "not reviewed")
        row.update({t: c["tiers"][t] for t in TIER_ORDER})
        row.update({"present but leaf": c["covered_but_leaf"],
                    "present, in relations": c["covered_in_relations"]})
        rows.append(row)
    return pd.DataFrame(rows)


def _read_csv(path: Path) -> pd.DataFrame:
    if not path.exists() or path.stat().st_size == 0:
        return pd.DataFrame()
    return pd.read_csv(path, keep_default_na=False, dtype=str)


def _run(source: str, ref_paths: list[Path], meta: tuple[str, bytes] | None, workdir: Path,
         cache: Path) -> None:
    meta_path = None
    if meta:
        meta_path = workdir / "meta.yaml"
        meta_path.write_bytes(meta[1])
    out = workdir / "results"
    summary = run_audit(source, ref_paths, out, meta_path, cache)
    reviewed = reviewed_for(summary, {p.stem: p for p in ref_paths})
    st.session_state["result"] = {"summary": summary, "out": str(out), "reviewed": reviewed}


def sidebar() -> None:
    st.sidebar.caption(f"Fitness-for-use audit of biomedical ontologies · v{__version__}")

    if "acronym" in st.session_state:  # keep a typed acronym when switching to another source and back
        st.session_state["acronym"] = st.session_state["acronym"]
    st.sidebar.header("1. Ontology")
    mode = st.sidebar.radio("Source", ["BioPortal acronym", "OWL file", "KGX files (advanced)"],
                            label_visibility="collapsed",
                            help="Audit one ontology at a time.")
    uploads, acronym, ready, hint = [], "", False, ""
    if mode == "OWL file":
        f = st.sidebar.file_uploader("One OWL file (OWL/XML, functional syntax, RDF/XML or Turtle)",
                                     type=OWL_TYPES, accept_multiple_files=False)
        uploads = [f] if f else []
        ready, hint = bool(f), "Upload an OWL file to enable Run audit."
    elif mode == "KGX files (advanced)":
        st.sidebar.caption(
            "KGX files are tables of an ontology's classes (nodes) and links (edges), made by "
            "[KG-BioPortal](https://github.com/ncbo/kg-bioportal), not by BioPortal itself. "
            "The acronym option downloads them for you and keeps a copy in "
            "`.cache/ontofit/kgx/<ACRONYM>` in your user folder; upload that pair here.")
        nodes = st.sidebar.file_uploader("Nodes file (NAME_nodes.tsv)", type=["tsv"], key="kgx_nodes")
        edges = st.sidebar.file_uploader("Edges file (NAME_edges.tsv)", type=["tsv"], key="kgx_edges")
        uploads = [f for f in (nodes, edges) if f]
        ready = bool(nodes and edges)
        hint = ("Add the edges file too." if nodes and not edges else
                "Add the nodes file too." if edges and not nodes else
                "Upload the nodes and the edges file to enable Run audit.")
    else:
        acronym = st.sidebar.text_input("BioPortal acronym", placeholder="e.g. SEPON", key="acronym",
                                        help="Downloads the ontology's KGX files from KG-BioPortal "
                                             "(needs internet). Press Enter after typing.").strip()
        ready, hint = bool(acronym), "Type an acronym (e.g. SEPON) and press Enter to enable Run audit."

    st.sidebar.header("2. Reference lists")
    shipped = bundled_refs()
    chosen = []
    groups: dict[str, list[str]] = {}
    for stem in shipped:
        role = ref_title(stem).split(": ", 1)[0] if ": " in ref_title(stem) else "Other bundled lists"
        groups.setdefault(role, []).append(stem)
    for role, stems in groups.items():
        st.sidebar.markdown(f"**{role}**", help=ROLE_HELP.get(role))
        for stem in stems:
            label = ref_title(stem).split(": ", 1)[-1]
            if st.sidebar.checkbox(label, value=True, key=f"ref_{stem}"):
                chosen.append(stem)
    extra = st.sidebar.file_uploader(
        "Your own lists (CSV with concept_id, label, synonyms, category, role, source)",
        type=["csv"], accept_multiple_files=True)

    with st.sidebar.expander("Advanced: metadata file (optional)"):
        st.caption("A small YAML file with facts that are not inside the ontology file, such as its "
                   "release status, release date, contact, homepage and publication. The FAIR "
                   "checks use it; anything left out is reported as unknown, not as a failure.")
        st.download_button("Download an example file", EXAMPLE_META.read_bytes() if EXAMPLE_META.exists()
                           else b"", file_name="metadata_example.yaml", mime="text/yaml",
                           width="stretch", disabled=not EXAMPLE_META.exists())
        meta = st.file_uploader("Metadata YAML", type=["yaml", "yml"])

    clicked = st.sidebar.button("Run audit", type="primary", width="stretch", disabled=not ready)
    if not ready:
        st.sidebar.caption(hint)
    if not clicked:
        return
    if not uploads and not acronym:
        notify("warning", "Nothing to audit yet",
               "Upload an OWL file or a KGX build, or type a BioPortal acronym, then press **Run audit**.")
        return
    workdir = Path(tempfile.mkdtemp(prefix="ontofit-"))
    ref_paths = [shipped[s] for s in chosen]
    for f in extra or []:
        p = workdir / "refs" / Path(f.name).name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(f.getvalue())
        ref_paths.append(p)
    what = ", ".join(f.name for f in uploads) if uploads else acronym
    overlay = st.empty()
    overlay.markdown(busy_overlay_html(what), unsafe_allow_html=True)
    try:
        if uploads:
            source = materialise([(f.name, f.getvalue()) for f in uploads], workdir / "input")
            cache = workdir / ".cache"
        else:
            source, cache = acronym, Path.home() / ".cache" / "ontofit"
        _run(str(source), ref_paths, (meta.name, meta.getvalue()) if meta else None, workdir, cache)
    except UploadError as e:
        overlay.empty()
        notify("warning", "Check the upload", str(e))
    except UnknownOntology as e:
        overlay.empty()
        notify("error", "Acronym not found",
               f"**{e.acronym}** is not an ontology acronym that KG-BioPortal provides.",
               suggestions=e.suggestions)
    except Exception as e:  # loader or network failure: show it, keep the app alive
        overlay.empty()
        st.session_state.pop("result", None)
        notify("error", "Audit failed", f"{type(e).__name__}: {e}")
    else:
        overlay.empty()
        res = st.session_state["result"]
        summary, reviewed = res["summary"], res.get("reviewed", {})
        lines = [f"**{summary['ontology']}** was audited: {summary['structure']['classes']:,} classes.",
                 "", "**Present (tool)**, the tool's lexical matches:"]
        for stem, c in summary["coverage"].items():
            pct = "n/a" if c["coverage"] is None else f"{c['coverage'] * 100:.1f}%"
            line = f"- {ref_title(stem)}: **{pct}** ({c['covered']} of {c['concepts']})"
            if stem in reviewed:
                k, n = reviewed[stem][:2]
                line += f"; suitable after review in the paper: {k} of {n} ({k / n * 100:.0f}%)"
            lines.append(line)
        note = matched_on(summary)
        lines.append("\n" + (note + " " if note else "")
                     + ("This file was recognised as SEPON V1.0.0 from its content (namespace, version "
                        "and class count), so the paper's two-reviewer figures are shown as suitable after review."
                        if reviewed else "These are candidate matches; experts have not reviewed them."))
        notify("success", "Audit finished", "\n".join(lines))


def busy_overlay_html(what: str) -> str:
    """A full-screen 'working' panel shown while the audit runs, so nobody misses it."""
    what = html.escape(what or "")
    return f"""
<div class="ontofit-busy" role="status" aria-live="assertive">
  <div class="ontofit-busy-card">
    <div class="ontofit-busy-spinner"></div>
    <div class="ontofit-busy-title">Running the audit&hellip;</div>
    <div class="ontofit-busy-what">{what}</div>
    <div class="ontofit-busy-note">Loading the ontology, checking its structure and metadata, and matching
    the reference lists. This takes a few seconds for SEPON and up to a few minutes for very large
    ontologies. Please keep this page open.</div>
  </div>
</div>
"""


def notify(kind: str, title: str, body: str, suggestions: list[tuple[str, str]] | None = None) -> None:
    """Queue a pop-up message; it opens at the end of this run, in the middle of the screen."""
    st.session_state["notice"] = {"kind": kind, "title": title, "body": body,
                                  "suggestions": suggestions or []}


def _use_acronym(acronym: str) -> None:
    st.session_state["acronym"] = acronym


def show_notice() -> None:
    notice = st.session_state.pop("notice", None)
    if not notice:
        return

    @st.dialog(notice["title"], width="medium")
    def popup() -> None:
        box = {"success": st.success, "warning": st.warning}.get(notice["kind"], st.error)
        icon = {"success": ":material/check_circle:", "warning": ":material/warning:"}.get(
            notice["kind"], ":material/error:")
        box(notice["body"], icon=icon)
        if notice["suggestions"]:
            st.markdown("**Did you mean:**")
            for acr, name in notice["suggestions"]:
                # The callback fills the Acronym box; the full rerun closes the pop-up
                # (a click inside a dialog otherwise reruns only the dialog).
                if st.button(f"{acr}: {name}" if name else acr, key=f"use_{acr}", width="stretch",
                             on_click=_use_acronym, args=(acr,)):
                    st.rerun()
            st.caption("Pick one to put it in the Acronym box, then press Run audit again. "
                       "For the sepsis ontology the acronym is SEPON.")
        if notice["kind"] == "success":
            st.caption("Browse the tabs, or download everything with **Download all results**.")
        if st.button("OK", type="primary", width="stretch"):
            st.rerun()

    popup()


def show_coverage(summary: dict, out: Path, reviewed: dict | None = None) -> None:
    reviewed = reviewed or {}
    if not summary["coverage"]:
        st.info("No reference list was selected, so there is no coverage to show.")
        return
    st.dataframe(coverage_table(summary, reviewed), hide_index=True, width="stretch")
    st.caption("**Present (tool)**: the tool proposed a class by an exact, core or fuzzy match. These are "
               "candidate matches, not reviewed results. **Suitable after review**: reviewers judged that "
               "a suitable class exists (verdict correct, or missed by the tool), the figure a paper "
               "reports; fill the verdict column of each CSV to review a new ontology. "
               + matched_on(summary))
    if reviewed:
        st.caption(SOURCE_NOTE + " Each row shows the count, the share and its 95% confidence interval.")
    for stem, c in summary["coverage"].items():
        with st.expander(ref_title(stem), expanded=len(summary["coverage"]) == 1):
            r = reviewed.get(stem)
            m = st.columns(5 if r else 4)
            m[0].metric("Concepts", c["concepts"])
            m[1].metric("Present (tool)", c["covered"])
            m[2].metric("Present (tool) %", "n/a" if c["coverage"] is None else f"{c['coverage'] * 100:.1f}%")
            m[3].metric("Present but bare leaf", c["covered_but_leaf"])
            if r:
                m[4].metric("Suitable after review (paper)", f"{r[0]} ({r[0] / r[1] * 100:.0f}%)")
            st.bar_chart(pd.DataFrame({"concepts": [c["tiers"][t] for t in TIER_ORDER]}, index=TIER_ORDER),
                         color=BLUE)
            cats = pd.DataFrame([{"category": k, **v} for k, v in c["by_category"].items()])
            if not cats.empty:
                st.markdown("**By category**")
                st.dataframe(cats, hide_index=True, width="stretch")
            df = _read_csv(out / f"coverage_{stem}.csv")
            tiers = st.multiselect("Show tiers", TIER_ORDER, default=TIER_ORDER, key=f"tiers_{stem}")
            st.dataframe(df[df["tier"].isin(tiers)] if not df.empty else df,
                         hide_index=True, width="stretch")
            st.download_button("Download coverage CSV", (out / f"coverage_{stem}.csv").read_bytes(),
                               file_name=f"coverage_{stem}.csv", mime="text/csv", key=f"dl_{stem}")


def show_structure(summary: dict, out: Path) -> None:
    s = summary["structure"]
    m = st.columns(5)
    m[0].metric("Classes", s["classes"])
    m[1].metric("Max depth", s["max_depth"])
    m[2].metric("Leaf share", f"{s['leaf_share'] * 100:.1f}%" if s["leaf_share"] is not None else "n/a")
    m[3].metric("Orphans", s["orphans"])
    m[4].metric("Hollow categories", len(s["hollow_categories"]))
    m = st.columns(5)
    m[0].metric("Properties", s["properties"])
    m[1].metric("Class relations", s["class_relations"])
    m[2].metric("Multi-parent", s["multi_parent_classes"])
    m[3].metric("Single-child", s["single_child_classes"])
    m[4].metric("Cycles", s["cycles"])
    st.markdown("**Top-level branches**")
    st.dataframe(_read_csv(out / "top_branches.csv"), hide_index=True, width="stretch")
    st.markdown("**Hollow categories** (leaf classes near the top whose sibling categories have content)")
    st.dataframe(_read_csv(out / "hollow_categories.csv"), hide_index=True, width="stretch")
    lab = summary["labels"]
    st.markdown(f"**Labels:** {lab['missing_label']} missing, {lab['duplicate_labels']} duplicated.")
    ann = summary.get("annotations")
    if ann:
        st.markdown("**Annotations** (share of classes)")
        st.dataframe(pd.DataFrame([{k: v for k, v in ann.items() if not isinstance(v, dict)}]),
                     hide_index=True, width="stretch")
    else:
        st.caption("Definitions, synonyms and cross-references are only assessed on OWL input.")


def results() -> None:
    res = st.session_state.get("result")
    if not res:
        st.image(str(ASSETS / "logo.svg"), width=260)
        st.markdown(
            "Audit how fit a biomedical ontology is for clinical use: structure, labels, FAIR metadata "
            "and coverage of reference concept lists.\n\n"
            "1. In the sidebar, type a **BioPortal acronym** (e.g. SEPON), or upload one **OWL file** "
            "(OWL/XML, functional syntax, RDF/XML, Turtle), or, under **KGX files (advanced)**, an "
            "ontology's `*_nodes.tsv` + `*_edges.tsv` pair. One ontology at a time.\n"
            "2. Pick the reference lists: the primary lists (Sepsis-3 with SOFA 1996, SSC 2021), "
            "the currency lists (SOFA-2, SSC 2026), MIMIC-Sepsis (used in both), or your own CSV.\n"
            "3. Press **Run audit**.\n\n"
            "Uploaded files stay on this computer; nothing is sent anywhere unless you use an acronym, "
            "which downloads the public KG-BioPortal build.")
        return
    summary, out = res["summary"], Path(res["out"])
    st.title(f"Audit: {summary['ontology']}")
    st.caption(f"Source: {summary['source']}")
    st.download_button("Download all results (.zip)", zip_folder(out),
                       file_name=f"ontofit_{summary['ontology']}.zip", mime="application/zip",
                       type="primary")
    tabs = st.tabs(["Coverage", "Structure", "Metadata (FAIR)", "Report"])
    with tabs[0]:
        show_coverage(summary, out, res.get("reviewed"))
    with tabs[1]:
        show_structure(summary, out)
    with tabs[2]:
        st.dataframe(pd.DataFrame(summary["fair"]), hide_index=True, width="stretch")
    with tabs[3]:
        report = (out / "report.md").read_text(encoding="utf-8")
        st.download_button("Download report.md", report, file_name="report.md", mime="text/markdown")
        st.download_button("Download summary.json", json.dumps(summary, indent=2, default=str),
                           file_name="summary.json", mime="application/json")
        st.markdown(report)


def main() -> None:
    st.set_page_config(page_title="ontofit", page_icon=str(ASSETS / "icon.svg"), layout="wide")
    st.logo(str(ASSETS / "logo.svg"), icon_image=str(ASSETS / "icon.svg"), size="large")
    st.markdown(CSS, unsafe_allow_html=True)
    sidebar()
    results()
    show_notice()


main()
