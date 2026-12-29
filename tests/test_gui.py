"""Tests for the upload helpers (no Streamlit needed) and the Streamlit app
(skipped when the gui extra is not installed)."""
import io
import tarfile
import zipfile
from pathlib import Path

import pytest

from ontofit.loaders import load
from ontofit.upload import UploadError, materialise, zip_folder

FIX = Path(__file__).parent / "fixtures"
ROOT = Path(__file__).resolve().parents[1]


def _kgx_files():
    return [(p.name, p.read_bytes()) for p in sorted((FIX / "toy").glob("*.tsv"))]


def test_materialise_owl(tmp_path):
    src = materialise([("toy.ofn", (FIX / "toy.ofn").read_bytes())], tmp_path)
    assert src.is_file()
    assert "Septic Shock" in {c.label for c in load(src).classes.values()}


def test_materialise_kgx_pair(tmp_path):
    src = materialise(_kgx_files(), tmp_path)
    assert src.is_dir() and src.name == "toy"
    assert load(src).name == "toy"


def test_materialise_zip_ignores_paths(tmp_path):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, data in _kgx_files():
            zf.writestr(f"../../evil/{name}", data)
        zf.writestr("README.txt", "ignored")
    src = materialise([("toy.zip", buf.getvalue())], tmp_path / "w")
    assert src.parent == tmp_path / "w"
    assert not (tmp_path / "evil").exists()
    assert len(load(src).classes) == 8


def test_materialise_tar_gz(tmp_path):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for name, data in _kgx_files():
            info = tarfile.TarInfo(f"build/{name}")
            info.size = len(data)
            tf.addfile(info, io.BytesIO(data))
    assert materialise([("toy.tar.gz", buf.getvalue())], tmp_path).is_dir()


@pytest.mark.parametrize("files, msg", [
    ([], "upload an ontology"),
    ([("notes.docx", b"x")], "not an ontology file"),
    ([("toy_nodes.tsv", b"id\n")], "add the matching \\*_edges.tsv"),
    ([("a.owl", b""), ("b.owl", b"")], "one OWL file at a time. You uploaded 2: a.owl, b.owl"),
    ([("a.owl", b""), ("x_nodes.tsv", b""), ("x_edges.tsv", b"")], "not both"),
    ([("a_nodes.tsv", b""), ("a_edges.tsv", b""), ("b_nodes.tsv", b""), ("b_edges.tsv", b"")],
     "one KGX build at a time"),
    ([("empty.zip", b"PK\x05\x06" + b"\0" * 18)], "does not contain"),
])
def test_materialise_rejects(tmp_path, files, msg):
    with pytest.raises(UploadError, match=msg):
        materialise(files, tmp_path)


def test_zip_folder(tmp_path):
    (tmp_path / "a.csv").write_text("x", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.md").write_text("y", encoding="utf-8")
    names = zipfile.ZipFile(io.BytesIO(zip_folder(tmp_path))).namelist()
    assert sorted(names) == ["a.csv", "sub/b.md"]


def test_cli_gui_without_streamlit(monkeypatch, capsys):
    import builtins
    from ontofit import cli

    real = builtins.__import__

    def fake(name, *a, **k):
        if name == "streamlit":
            raise ImportError
        return real(name, *a, **k)

    monkeypatch.setattr(builtins, "__import__", fake)
    assert cli.run_gui() == 1
    assert "pip install" in capsys.readouterr().err


# --- the Streamlit app itself -------------------------------------------------
st_testing = pytest.importorskip("streamlit.testing.v1")
APP = str(ROOT / "src" / "ontofit" / "gui.py")


def test_app_starts_with_bundled_lists(monkeypatch):
    monkeypatch.setenv("ONTOFIT_REFS", str(ROOT / "refs"))
    at = st_testing.AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    picked = [c.key.removeprefix("ref_") for c in at.sidebar.checkbox if c.value]
    # The paper's order (Table 4): two primary lists (refs/archive), MIMIC-Sepsis (both), two currency lists.
    assert picked == ["sepsis3_definition_sofa1996", "ssc2021_concepts", "mimic_sepsis_variables",
                      "sepsis3_definition", "ssc2026_concepts"]
    from ontofit.gui import ref_title
    assert [ref_title(p).split(":")[0] for p in picked] == ["Primary", "Primary", "Primary and currency",
                                                            "Currency", "Currency"]
    assert at.sidebar.radio[0].options == ["BioPortal acronym", "OWL file", "KGX files (advanced)"]


def test_app_shows_results(monkeypatch, tmp_path):
    """Run the audit the way the Run button does, then check the result tabs render."""
    from ontofit.cli import run_audit

    out = tmp_path / "results"
    refs = sorted((ROOT / "refs").glob("*.csv"))
    summary = run_audit(str(FIX / "toy"), refs, out, cache=tmp_path)
    at = st_testing.AppTest.from_file(APP, default_timeout=60)
    at.session_state["result"] = {"summary": summary, "out": str(out)}
    at.run()
    assert not at.exception
    assert at.title[0].value == "Audit: toy"
    assert [t.label for t in at.tabs] == ["Coverage", "Structure", "Metadata (FAIR)", "Report"]
    assert len(at.main.expander) == 3  # one per reference list


def _dialog_text(at) -> str:
    """Text of every alert on the page, pop-ups included."""
    return " ".join(str(e.value) for kind in ("success", "warning", "error") for e in getattr(at, kind))


def test_run_button_waits_for_an_ontology(monkeypatch):
    monkeypatch.setenv("ONTOFIT_REFS", str(ROOT / "refs"))
    at = st_testing.AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    assert at.sidebar.button[0].disabled
    assert any("enable Run audit" in c.value for c in at.sidebar.caption)
    at.sidebar.text_input[0].set_value("SEPON").run()
    assert not at.sidebar.button[0].disabled
    at.sidebar.radio[0].set_value("OWL file").run()
    assert at.sidebar.button[0].disabled
    at.sidebar.radio[0].set_value("KGX files (advanced)").run()
    assert at.sidebar.button[0].disabled
    assert any("KG-BioPortal" in c.value for c in at.sidebar.caption)


def test_example_metadata_file_is_valid():
    import yaml
    from ontofit.gui import EXAMPLE_META
    from ontofit.metadata import CHECKS

    data = yaml.safe_load(EXAMPLE_META.read_text(encoding="utf-8"))
    assert set(data) >= {"status", "released", "contact", "homepage", "publication", "audit_date"}
    assert set(data) - {"audit_date", "released"} <= {key for key, *_ in CHECKS}


def test_app_unknown_acronym_suggests(monkeypatch):
    from ontofit import loaders

    def missing(acronym, dest):
        raise loaders.UnknownOntology(acronym)

    monkeypatch.setenv("ONTOFIT_REFS", str(ROOT / "refs"))
    monkeypatch.setattr(loaders, "fetch_kgx", missing)
    monkeypatch.setattr(loaders, "suggest_acronyms", lambda q, cache=None, k=3: [("SEPON", "Sepsis Ontology")])
    at = st_testing.AppTest.from_file(APP, default_timeout=60).run()
    at.sidebar.radio[0].set_value("BioPortal acronym").run()
    at.sidebar.text_input[0].set_value("SEPSIS").run()
    at.sidebar.button[0].click().run()
    assert not at.exception
    assert "SEPSIS" in _dialog_text(at)
    use = [b for b in at.button if b.label.startswith("SEPON")]
    assert use
    use[0].click().run()
    assert at.sidebar.text_input[0].value == "SEPON"
    assert not _busy_left(at)


def test_app_success_popup(monkeypatch):
    monkeypatch.setenv("ONTOFIT_REFS", str(ROOT / "refs"))
    from ontofit import loaders
    monkeypatch.setattr(loaders, "fetch_kgx", lambda acronym, dest: FIX / "toy")
    at = st_testing.AppTest.from_file(APP, default_timeout=60).run()
    at.sidebar.radio[0].set_value("BioPortal acronym").run()
    at.sidebar.text_input[0].set_value("toy").run()
    at.sidebar.button[0].click().run()
    assert not at.exception
    assert "was audited" in _dialog_text(at)
    assert not _busy_left(at)  # the big loading panel is removed once the audit ends


def _busy_left(at):
    return any('class="ontofit-busy"' in m.value for m in at.markdown)


def test_busy_overlay_html():
    from ontofit.gui import busy_overlay_html

    out = busy_overlay_html("a<b>.owl")
    assert "Running the audit" in out and "ontofit-busy" in out
    assert "a&lt;b&gt;.owl" in out and "<b>" not in out


def test_theme_matches_config_toml():
    tomllib = pytest.importorskip("tomllib")  # Python 3.11+
    from ontofit.cli import THEME

    cfg = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))["theme"]
    flat = {k: v for k, v in cfg.items() if k != "sidebar"}
    flat.update({f"sidebar.{k}": v for k, v in cfg["sidebar"].items()})
    assert flat == THEME


def test_logo_files_exist():
    assets = ROOT / "src" / "ontofit" / "assets"
    assert (assets / "logo.svg").read_text(encoding="utf-8").startswith("<svg")
    assert (assets / "icon.svg").read_text(encoding="utf-8").startswith("<svg")


def test_suggest_acronyms(monkeypatch):
    from ontofit import loaders

    entries = [{"id": "SEPON", "name": "Sepsis Ontology"}, {"id": "HFO", "name": "Heart Failure Ontology"},
               {"id": "SEPIO", "name": "Scientific Evidence and Provenance Information Ontology"}]
    monkeypatch.setattr(loaders, "_stats_entries", lambda cache=None: entries)
    assert loaders.suggest_acronyms("SEPSIS")[0][0] == "SEPON"
    assert loaders.suggest_acronyms("HF0")[0][0] == "HFO"
    assert loaders.suggest_acronyms("zzzz") == []


def test_unknown_acronym_message_is_friendly():
    from ontofit.loaders import UnknownOntology

    e = UnknownOntology("SEPSIS", [("SEPON", "Sepsis Ontology")])
    assert str(e).startswith("'SEPSIS' is not") and "Did you mean: SEPON (Sepsis Ontology)?" in str(e)


def test_every_text_file_access_names_utf8():
    """Windows defaults to a legacy code page (cp1252), which cannot write characters such
    as the full-width colon found in some ontologies. Every text read/write must say utf-8."""
    import re

    bad = []
    for path in list((ROOT / "src").rglob("*.py")) + list((ROOT / "scripts").glob("*.py")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\b(read_text|write_text)\(|(?<![.\w])open\(", line) and "encoding=" not in line and "\"rb\"" not in line:
                bad.append(f"{path.name}:{n}: {line.strip()}")
    assert not bad, bad


def test_report_with_non_latin_labels_round_trips(tmp_path):
    from ontofit.cli import run_audit

    kgx = tmp_path / "wide"
    kgx.mkdir()
    for f in (FIX / "toy").glob("*.tsv"):
        text = f.read_text(encoding="utf-8").replace("Septic Shock", "Septic Shock\uff1a severe")
        (kgx / f.name.replace("toy", "wide")).write_text(text, encoding="utf-8")
    run_audit(str(kgx), [], tmp_path / "out", cache=tmp_path)
    assert "\uff1a" in (tmp_path / "out" / "report.md").read_text(encoding="utf-8")


# ---- Windows double-click launchers -------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("name", ["1_install.bat", "2_start_app.bat"])
def test_bat_files_are_crlf_ascii(name):
    raw = (ROOT / name).read_bytes()
    raw.decode("ascii")  # cmd.exe reads .bat files in the console code page
    assert raw.count(b"\n") == raw.count(b"\r\n"), "every line must end in CRLF"
    text = raw.decode("ascii")
    assert 'cd /d "%~dp0"' in text  # works wherever the folder is unzipped


def test_bat_files_call_the_package():
    install = (ROOT / "1_install.bat").read_text(encoding="ascii")
    start = (ROOT / "2_start_app.bat").read_text(encoding="ascii")
    assert 'pip install -e ".[gui]"' in install
    assert "-m ontofit gui" in start
    assert (ROOT / "src" / "ontofit" / "__main__.py").is_file()


def test_python_dash_m_ontofit():
    import subprocess, sys
    out = subprocess.run([sys.executable, "-m", "ontofit", "--help"], capture_output=True, text=True, cwd=ROOT)
    assert out.returncode == 0 and "gui" in out.stdout


def test_gui_skips_email_prompt(monkeypatch):
    import ontofit.cli as cli
    seen = {}
    monkeypatch.setattr(cli.subprocess, "call", lambda cmd, env=None: seen.setdefault("cmd", cmd) and 0)
    cli.run_gui()
    cmd = seen["cmd"]
    assert cmd[cmd.index("--server.showEmailPrompt") + 1] == "false"
