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
        raise UploadError(f"{name} does not contain an OWL file or a KGX *_nodes.tsv/*_edges.tsv pair.")
    return out


def materialise(files: list[tuple[str, bytes]], workdir: Path) -> Path:
    """Write uploaded ``(file name, bytes)`` pairs under ``workdir`` and return
    the path to pass to ``load``: an OWL file, or a folder with a KGX pair."""
    if not files:
        raise UploadError("Please upload an ontology file first.")
    flat: list[tuple[str, bytes]] = []
    for name, data in files:
        name = Path(name).name
        if name.lower().endswith(ARCHIVE_SUFFIXES):
            flat += _unpack(name, data)
        elif _is_wanted(name):
            flat.append((name, data))
        else:
            raise UploadError(f"{name} is not an ontology file. Upload an OWL file "
                              f"({', '.join(sorted(OWL_SUFFIXES))}), a KGX *_nodes.tsv/*_edges.tsv pair, or a .zip of either.")

    nodes = [f for f in flat if f[0].lower().endswith("_nodes.tsv")]
    edges = [f for f in flat if f[0].lower().endswith("_edges.tsv")]
    owl = [f for f in flat if Path(f[0]).suffix.lower() in OWL_SUFFIXES]
    if (nodes or edges) and owl:
        raise UploadError("Please upload either one OWL file or one KGX build, not both. "
                          "Remove the extra files and run again.")
    if nodes or edges:
        if len(nodes) > 1 or len(edges) > 1:
            raise UploadError("Please upload one KGX build at a time: one *_nodes.tsv and one *_edges.tsv. "
                              f"You uploaded: {', '.join(n for n, _ in nodes + edges)}.")
        if not nodes or not edges:
            have, need = ("nodes", "*_edges.tsv") if nodes else ("edges", "*_nodes.tsv")
            raise UploadError(f"A KGX build has two files. Only the {have} file arrived; "
                              f"please add the matching {need} as well.")
        stem = nodes[0][0][: -len("_nodes.tsv")]
        folder = Path(workdir) / (stem or "ontology")
        folder.mkdir(parents=True, exist_ok=True)
        for name, data in (nodes[0], edges[0]):
            (folder / name).write_bytes(data)
        return folder
    if len(owl) > 1:
        raise UploadError(f"Please upload one OWL file at a time. You uploaded {len(owl)}: "
                          f"{', '.join(n for n, _ in owl)}. Audit them one after another, "
                          "or use `ontofit compare` on the command line.")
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
