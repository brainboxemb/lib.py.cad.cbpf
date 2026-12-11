"""Build a non-publishing History reader experiment from exact rendered bytes."""

import argparse
import gzip
import hashlib
import html
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import quote

_STORE = "_history_storage"


def prepare_gzip_preview(
    source: Path,
    target: Path,
    loader: Path,
    *,
    step: str,
    repository: str,
    published: str,
) -> dict:
    """Copy the real DEV render and replace only selected HTML with test entries."""
    if (
        target.exists()
        or target.resolve().is_relative_to(source.resolve())
        or not re.fullmatch(r"step[0-9]{4}", step)
        or not re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", repository)
        or not re.fullmatch(r"[a-f0-9]{40}", published)
        or (source / _STORE).exists()
        or any(path.is_symlink() for path in source.rglob("*"))
    ):
        raise ValueError("Invalid History preview inputs")
    pages = sorted((source / "history" / step).rglob("index.html"))
    if not pages:
        raise ValueError("Selected History preview has no pages")
    shutil.copytree(source, target)
    store = target / _STORE
    store.mkdir()
    loader_name = write_loader(store, loader)
    old_bytes = entry_bytes = 0
    for page in pages:
        relative = page.relative_to(source).as_posix()
        raw = page.read_bytes()
        entry = write_gzip_entry(
            raw,
            store,
            "dev/" + relative,
            store_route="dev/" + _STORE,
            loader_name=loader_name,
            repository=repository,
            published=published,
        )
        (target / relative).write_bytes(entry)
        old_bytes += len(raw)
        entry_bytes += len(entry)
    original_size = _size(source)
    candidate_size = _size(target)
    objects = list(store.glob("*.bin"))
    object_bytes = sum(path.stat().st_size for path in objects)
    loader_bytes = (store / loader_name).stat().st_size
    if (
        candidate_size
        != original_size - old_bytes + entry_bytes + object_bytes + loader_bytes
    ):
        raise ValueError("Preview accounting differs")
    return {
        "pages": len(pages),
        "original_bytes": original_size,
        "preview_bytes": candidate_size,
        "original_selected_bytes": old_bytes,
        "entry_bytes": entry_bytes,
        "objects": len(objects),
        "object_bytes": object_bytes,
        "loader_bytes": loader_bytes,
        "publication_authorized": False,
    }


def write_loader(store: Path, loader: Path) -> str:
    """Write a content-fingerprinted loader for immutable History assets."""
    raw = loader.read_bytes()
    name = "loader-" + hashlib.sha256(raw).hexdigest() + ".js"
    target = store / name
    if target.exists() and target.read_bytes() != raw:
        raise ValueError("History loader digest collision")
    target.write_bytes(raw)
    return name


def write_gzip_entry(
    raw: bytes,
    store: Path,
    route: str,
    *,
    store_route: str,
    loader_name: str,
    repository: str,
    published: str,
) -> bytes:
    """Write an exact compressed object and return its same-route entry document."""
    digest = hashlib.sha256(raw).hexdigest()
    obj = store / (digest + ".bin")
    if not obj.exists():
        obj.write_bytes(gzip.compress(raw, compresslevel=6, mtime=0))
    if gzip.decompress(obj.read_bytes()) != raw:
        raise ValueError("Preview object does not reconstruct the original page")
    parent = posixpath.dirname(route)
    asset = posixpath.relpath(f"{store_route}/{obj.name}", parent)
    script = posixpath.relpath(f"{store_route}/{loader_name}", parent)
    fallback = f"https://github.com/{repository}/blob/{published}/" + quote(
        route, safe="/"
    )
    return _entry(asset, script, digest, len(raw), fallback).encode("utf-8")


def _entry(asset: str, script: str, digest: str, size: int, fallback: str) -> str:
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>History reader experiment</title></head><body>"
        f'<main id="history-storage-entry" data-object="{html.escape(asset)}" '
        f'data-sha256="{digest}" data-bytes="{size}">'
        '<p id="history-storage-status" role="status">Loading History page...</p>'
        "<p>JavaScript is required by this experimental reader.</p>"
        f'<p><a href="{html.escape(fallback)}">Original published HTML source</a></p>'
        "</main>"
        f'<script src="{html.escape(script)}" defer></script></body></html>\n'
    )


def _size(root: Path) -> int:
    return sum(path.stat().st_size for path in root.rglob("*") if path.is_file())


def main() -> None:
    """Prepare a separate experimental render for browser qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--loader", type=Path, required=True)
    parser.add_argument("--step", required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--published", required=True)
    args = parser.parse_args()
    report = prepare_gzip_preview(
        args.source,
        args.target,
        args.loader,
        step=args.step,
        repository=args.repository,
        published=args.published,
    )
    print("Experimental gzip reader: " + json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
