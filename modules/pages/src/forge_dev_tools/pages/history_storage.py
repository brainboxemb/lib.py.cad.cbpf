"""Measure lossless storage of rendered History HTML without changing its routes."""

import gzip
import hashlib
import json
import re
from collections.abc import Iterable
from pathlib import Path
from tempfile import TemporaryDirectory

_PACK_TARGET = 256 * 1024
_MAIN = re.compile(rb"<main\b[^>]*>.*?</main>", re.S)
_NAV = re.compile(rb'<nav class="forge-history-nav"[^>]*>.*?</nav>', re.S)


def measure_storage(
    pages: Iterable[tuple[str, bytes]], target: Path, *, limit: int = _PACK_TARGET
) -> dict:
    """Write and verify actual compressed fragments, packs and route manifests."""
    if limit <= 0 or target.exists():
        raise ValueError("Invalid storage proof destination or pack limit")
    target.mkdir(parents=True)
    routes: dict[str, dict] = {}
    original_bytes = standalone_bytes = logical_fragments = split_pages = 0
    with TemporaryDirectory(prefix="history-fragments-") as directory:
        objects = Path(directory)
        for route, raw in pages:
            if route in routes or not raw:
                raise ValueError("Duplicate or empty History page")
            pieces = _split(raw)
            split_pages += len(pieces) > 1
            keys = []
            for piece in pieces:
                key = _digest(piece)
                dest = objects / key
                if dest.exists():
                    if gzip.decompress(dest.read_bytes()) != piece:
                        raise ValueError("Fragment digest collision")
                else:
                    dest.write_bytes(_compress(piece))
                keys.append(key)
            routes[route] = {
                "sha256": _digest(raw),
                "bytes": len(raw),
                "fragments": keys,
            }
            original_bytes += len(raw)
            standalone_bytes += len(_compress(raw))
            logical_fragments += len(keys)
        if not routes:
            raise ValueError("No History pages selected")
        index = _pack(objects, target, limit)
        unique_fragments = len(index)
    _write_json(target / "fragments.json", index)
    _write_json(target / "routes.json", routes)
    verify_storage(target, routes)
    packs = list(target.glob("*.bin"))
    pack_bytes = sum(path.stat().st_size for path in packs)
    index_bytes = (target / "fragments.json").stat().st_size
    route_bytes = (target / "routes.json").stat().st_size
    return {
        "pages": len(routes),
        "split_pages": split_pages,
        "original_bytes": original_bytes,
        "standalone_gzip_bytes": standalone_bytes,
        "logical_fragments": logical_fragments,
        "unique_fragments": unique_fragments,
        "packs": len(packs),
        "pack_bytes": pack_bytes,
        "max_pack_bytes": max(path.stat().st_size for path in packs),
        "oversized_packs": sum(path.stat().st_size > limit for path in packs),
        "fragment_index_bytes": index_bytes,
        "route_manifest_bytes": route_bytes,
        "storage_bytes": pack_bytes + index_bytes + route_bytes,
        "verified_pages": len(routes),
        "website_candidate": False,
    }


def verify_storage(target: Path, expected: dict[str, dict]) -> None:
    """Reject changed manifests, missing objects and corrupted reconstructed pages."""
    routes = json.loads((target / "routes.json").read_text(encoding="utf-8"))
    index = json.loads((target / "fragments.json").read_text(encoding="utf-8"))
    if routes != expected:
        raise ValueError("Route manifest differs from original page inventory")
    used: set[str] = set()
    packs: set[str] = set()
    for route, record in routes.items():
        page = hashlib.sha256()
        size = 0
        for key in record["fragments"]:
            name, offset, length = index[key]
            if (
                not re.fullmatch(r"[a-f0-9]{64}\.bin", name)
                or type(offset) is not int
                or type(length) is not int
                or offset < 0
                or length <= 0
            ):
                raise ValueError("Invalid fragment descriptor")
            raw = (target / name).read_bytes()
            if _digest(raw) != name[:-4] or offset + length > len(raw):
                raise ValueError("Invalid pack digest or range")
            fragment = gzip.decompress(raw[offset : offset + length])
            if _digest(fragment) != key:
                raise ValueError("Invalid fragment digest")
            page.update(fragment)
            size += len(fragment)
            used.add(key)
            packs.add(name)
        if page.hexdigest() != record["sha256"] or size != record["bytes"]:
            raise ValueError(f"Reconstructed page differs: {route}")
    if used != index.keys() or packs != {path.name for path in target.glob("*.bin")}:
        raise ValueError("Incomplete pack or fragment inventory")


def _split(raw: bytes) -> list[bytes]:
    """Split only a unique main/navigation pair; otherwise retain the full page."""
    mains = list(_MAIN.finditer(raw))
    if len(mains) != 1:
        return [raw]
    main = mains[0]
    navs = list(_NAV.finditer(main[0]))
    if len(navs) != 1:
        return [raw]
    nav = navs[0]
    start, end = main.start() + nav.start(), main.start() + nav.end()
    pieces = [
        raw[: main.start()],
        raw[main.start() : start],
        raw[start:end],
        raw[end : main.end()],
        raw[main.end() :],
    ]
    return [piece for piece in pieces if piece]


def _pack(objects: Path, target: Path, limit: int) -> dict[str, list]:
    """Pack independent gzip members; a large member receives a dedicated pack."""
    index: dict[str, list] = {}
    pending: list[tuple[str, int, int]] = []
    payload = bytearray()

    def flush() -> None:
        if not pending:
            return
        raw = bytes(payload)
        name = _digest(raw) + ".bin"
        path = target / name
        if path.exists() and path.read_bytes() != raw:
            raise ValueError("Pack digest collision")
        path.write_bytes(raw)
        for key, offset, length in pending:
            index[key] = [name, offset, length]
        pending.clear()
        payload.clear()

    for path in sorted(objects.iterdir()):
        raw = path.read_bytes()
        if pending and len(payload) + len(raw) > limit:
            flush()
        pending.append((path.name, len(payload), len(raw)))
        payload.extend(raw)
    flush()
    return index


def _compress(raw: bytes) -> bytes:
    return gzip.compress(raw, compresslevel=6, mtime=0)


def _digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _write_json(path: Path, value: dict) -> None:
    path.write_text(
        json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
