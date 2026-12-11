"""Prepare a bounded original-versus-compressed History browser sample."""

import argparse
import json
import re
import shutil
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

from forge_dev_tools.pages import history_capacity
from forge_dev_tools.pages.evidence_fetch import prefetch_blobs
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_inline import write_inline_entry
from forge_dev_tools.pages.history_preview import write_gzip_entry, write_loader

_TARGET = "refs/heads/gh-pages"
_STORE = "_history_storage"
_ASSET = re.compile(
    r"(?:dev/)?history/(?:css/.+|js/.+|images/.+|favicon[^/]*|"
    r"apple-touch-icon\.png|site\.webmanifest)"
)
_ROUTES = (
    "history/step0001/index.html",
    "dev/history/step0001/index.html",
    "history/step0040/index.html",
    "dev/history/step0040/api/components/index.html",
    "history/step0083/api/primitives2d/index.html",
    "dev/history/step0083/api/primitives2d/index.html",
    "history/step0113/api/components/index.html",
    "dev/history/step0113/api/components/index.html",
    "history/step0113/specifications/features/sheet-metal/index.html",
    "dev/history/step0113/specifications/features/sheet-metal/index.html",
    "history/step0134/index.html",
    "dev/history/step0134/index.html",
    "history/step0135/index.html",
    "dev/history/step0135/index.html",
    "history/step0137/index.html",
    "dev/history/step0137/index.html",
    "history/step0137/api/components/index.html",
    "dev/history/step0137/api/components/index.html",
)


def prepare_sample(
    repo: Path,
    site: Path,
    repository: str,
    loader: Path,
    output: Path,
    *,
    inline_loader: Path | None = None,
) -> None:
    """Copy the exact selected published pages/assets and generate their entries."""
    if output.exists():
        raise ValueError("Invalid original browser sample destination")
    observed = remote_refs(repo, (_TARGET,))
    published = observed[_TARGET]
    if published is None:
        raise ValueError("Published History unavailable")
    fetch_tips(repo, observed)
    reader = GitSource(repo)
    tree = reader.root_tree(published)
    if tree is None:
        raise ValueError("Published tree unavailable")
    entries = history_capacity._blob_entries(repo, tree)
    if not set(_ROUTES) <= entries.keys():
        raise ValueError("Published browser sample routes unavailable")
    assets = sorted(path for path in entries if _ASSET.fullmatch(path))
    if not assets:
        raise ValueError("Published History assets unavailable")
    selected = sorted(set(_ROUTES) | set(assets))
    identities = sorted({entries[path][1] for path in selected})
    for start in range(0, len(identities), 256):
        prefetch_blobs(repo, identities[start : start + 256])
    original = output / "original"
    for path in selected:
        target = original / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(reader.read_bytes(published, path))
    compressed = output / "gzip"
    shutil.copytree(original, compressed)
    for route in _ROUTES:
        prefix = "dev/" if route.startswith("dev/") else ""
        store_route = prefix + "history/" + _STORE
        store = compressed / store_route
        store.mkdir(exist_ok=True)
        loader_name = write_loader(store, loader)
        (compressed / route).write_bytes(
            write_gzip_entry(
                (original / route).read_bytes(),
                store,
                route,
                store_route=store_route,
                loader_name=loader_name,
                repository=repository,
                published=published,
            )
        )
    if inline_loader is not None:
        inline_site = output / "inline"
        shutil.copytree(original, inline_site)
        for route in _ROUTES:
            prefix = "dev/" if route.startswith("dev/") else ""
            store_route = prefix + "history/" + _STORE
            store = inline_site / store_route
            store.mkdir(exist_ok=True)
            loader_name = write_loader(store, inline_loader)
            (inline_site / route).write_bytes(
                write_inline_entry(
                    (original / route).read_bytes(),
                    route,
                    store_route=store_route,
                    loader_name=loader_name,
                    repository=repository,
                    published=published,
                )
            )
    base = urlsplit(
        tomllib.loads((site / "current/hugo.toml").read_text())["baseURL"]
    ).path.rstrip("/")
    if not re.fullmatch(r"/[A-Za-z0-9_.-]+", base):
        raise ValueError("Unexpected browser sample base path")
    report = {
        "published_sha": published,
        "base_path": base,
        "routes": _ROUTES,
        "asset_count": len(assets),
        "publication_authorized": False,
    }
    (output / "sample.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Original History browser sample: " + json.dumps(report), flush=True)


def main() -> None:
    """Build read-only browser inputs from the published original pages."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--loader", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--inline-loader", type=Path)
    args = parser.parse_args()
    prepare_sample(
        args.root.resolve(),
        args.site.resolve(),
        args.repository,
        args.loader.resolve(),
        args.output.resolve(),
        inline_loader=args.inline_loader,
    )


if __name__ == "__main__":
    main()
