"""Bounded read-only extraction of exact qualification evidence."""

import io
import json
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath

MAX_BYTES = 100 * 1024 * 1024
# Bound expansion separately from the compressed archive download.
MAX_UNPACKED_BYTES = 256 * 1024 * 1024


class StaleEvidence(ValueError):
    """The evidence was produced for a different tested revision."""


def extract_evidence(archive: bytes, output: Path, source: str) -> None:
    """Validate archive paths, size and provenance before writing data only."""
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        members = bundle.infolist()
        if sum(item.file_size for item in members) > MAX_UNPACKED_BYTES:
            raise ValueError("PR evidence exceeds unpacked size limit.")
        names = set()
        for item in members:
            path = PurePosixPath(item.filename)
            if (
                path.is_absolute()
                or ".." in path.parts
                or "\\" in item.filename
                or any(
                    part.startswith(".") or part != part.strip() for part in path.parts
                )
                or item.filename != path.as_posix() + ("/" if item.is_dir() else "")
                or stat.S_ISLNK(item.external_attr >> 16)
                or item.filename in names
                or not (
                    item.filename == "summary.json"
                    or re.fullmatch(r"step[0-9]{4}/[A-Za-z0-9_./(), -]+", item.filename)
                )
            ):
                raise ValueError(f"Unexpected evidence path: {item.filename}")
            names.add(item.filename)
        if "summary.json" not in names:
            raise StaleEvidence("No qualification summary.")
        summary = json.loads(bundle.read("summary.json"))
        if summary["source_sha"] != source or summary["mode"] != "qualification":
            raise StaleEvidence("Different tested revision.")
        for name in names:
            if name.endswith("/manifest.json"):
                manifest = json.loads(bundle.read(name))
                if manifest["source_sha"] != source:
                    raise StaleEvidence("Mixed evidence revisions.")
        for item in members:
            if item.is_dir():
                continue
            target = output / item.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(bundle.read(item))
