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
    (tmp_path / "a.csv").write_text("x")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.md").write_text("y")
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
    picked = at.sidebar.multiselect[0].value
    assert set(picked) == {"sepsis3_definition", "mimic_sepsis_variables", "ssc2026_concepts"}
    assert at.sidebar.radio[0].options == ["OWL file", "KGX build", "BioPortal acronym"]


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
    assert len(at.expander) == 3  # one per reference list


def test_app_reports_missing_input(monkeypatch):
    monkeypatch.setenv("ONTOFIT_REFS", str(ROOT / "refs"))
    at = st_testing.AppTest.from_file(APP, default_timeout=60).run()
    at.sidebar.button[0].click().run()
    assert any("Upload an ontology" in e.value for e in at.sidebar.warning)



def test_theme_matches_config_toml():
    tomllib = pytest.importorskip("tomllib")  # Python 3.11+
    from ontofit.cli import THEME

    cfg = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text())["theme"]
    flat = {k: v for k, v in cfg.items() if k != "sidebar"}
    flat.update({f"sidebar.{k}": v for k, v in cfg["sidebar"].items()})
    assert flat == THEME


def test_logo_files_exist():
    assets = ROOT / "src" / "ontofit" / "assets"
    assert (assets / "logo.svg").read_text().startswith("<svg")
    assert (assets / "icon.svg").read_text().startswith("<svg")
