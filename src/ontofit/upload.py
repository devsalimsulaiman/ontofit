"""Turn files uploaded through the GUI into something ``ontofit.loaders.load`` reads.

Kept free of Streamlit so it can be tested and reused. Accepted uploads:

- one OWL/RDF file (.owl, .owx, .ofn, .rdf, .xml, .ttl, .nt, .n3, .jsonld);
- a KGX pair: ``<name>_nodes.tsv`` and ``<name>_edges.tsv``;
- a .zip, .tar.gz or .tgz holding either of the above (only the ontology files
  are extracted, by base name, so archive paths cannot escape the work folder).
"""
from __future__ import annotations

import io
import tarfile
import zipfile
from pathlib import Path

OWL_SUFFIXES = {".owl", ".owx", ".ofn", ".rdf", ".xml", ".ttl", ".nt", ".n3", ".jsonld"}
ARCHIVE_SUFFIXES = (".zip", ".tar.gz", ".tgz")


class UploadError(ValueError):
    """The uploaded files do not make up one ontology."""


def _is_wanted(name: str) -> bool:
    n = name.lower()
    return n.endswith(("_nodes.tsv", "_edges.tsv")) or Path(n).suffix in OWL_SUFFIXES


def _unpack(name: str, data: bytes) -> list[tuple[str, bytes]]:
    out = []
    if name.lower().endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            for info in zf.infolist():
                base = Path(info.filename).name
                if not info.is_dir() and _is_wanted(base) and not base.startswith("."):
                    out.append((base, zf.read(info)))
    else:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
            for m in tf.getmembers():
                base = Path(m.name).name
                if m.isfile() and _is_wanted(base) and not base.startswith("."):
                    out.append((base, tf.extractfile(m).read()))
    if not out:
        raise UploadError(f"{name} holds no KGX *_nodes.tsv/*_edges.tsv or OWL file")
    return out


def materialise(files: list[tuple[str, bytes]], workdir: Path) -> Path:
    """Write uploaded ``(file name, bytes)`` pairs under ``workdir`` and return
    the path to pass to ``load``: an OWL file, or a folder with a KGX pair."""
    if not files:
        raise UploadError("no file uploaded")
    flat: list[tuple[str, bytes]] = []
    for name, data in files:
        name = Path(name).name
        if name.lower().endswith(ARCHIVE_SUFFIXES):
            flat += _unpack(name, data)
        elif _is_wanted(name):
            flat.append((name, data))
        else:
            raise UploadError(f"{name}: not an OWL/RDF file, a KGX TSV or an archive of them")

    nodes = [f for f in flat if f[0].lower().endswith("_nodes.tsv")]
    edges = [f for f in flat if f[0].lower().endswith("_edges.tsv")]
    owl = [f for f in flat if Path(f[0]).suffix.lower() in OWL_SUFFIXES]
    if nodes or edges:
        if len(nodes) != 1 or len(edges) != 1:
            raise UploadError("a KGX build needs exactly one *_nodes.tsv and one *_edges.tsv")
        if owl:
            raise UploadError("upload either a KGX pair or one OWL file, not both")
        stem = nodes[0][0][: -len("_nodes.tsv")]
        folder = Path(workdir) / (stem or "ontology")
        folder.mkdir(parents=True, exist_ok=True)
        for name, data in (nodes[0], edges[0]):
            (folder / name).write_bytes(data)
        return folder
    if len(owl) != 1:
        raise UploadError(f"expected one OWL file, got {len(owl)}")
    path = Path(workdir) / owl[0][0]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(owl[0][1])
    return path


def zip_folder(folder: Path) -> bytes:
    """Zip every file in an output folder, for a single download."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(Path(folder).rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(folder).as_posix())
    return buf.getvalue()
