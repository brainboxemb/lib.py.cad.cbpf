"""Rehearse compressed append bundles without changing production publication."""

import argparse
import json
import re
import shutil
from pathlib import Path

from forge_dev_tools.pages.history.records import append_record
from forge_dev_tools.pages.history_inline import write_inline_entry
from forge_dev_tools.pages.history_preview import write_entry, write_loader

_STEP = re.compile(r"step[0-9]{4}")
_STORE = "_history_storage"


def prepare_append_preview(
    source: Path,
    target: Path,
    loader: Path,
    *,
    lane: str,
    repository: str,
    records: list[dict[str, str]],
    inline: bool = False,
) -> dict:
    """Preserve the exact new render and add immutable, lane-owned HTML objects."""
    if (
        lane not in {"main", "dev"}
        or not re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", repository)
        or not source.is_dir()
        or source.is_symlink()
        or target.exists()
        or target.is_symlink()
        or target.resolve().is_relative_to(source.resolve())
        or any(path.is_symlink() for path in source.rglob("*"))
        or {path.name for path in source.iterdir()} != {"history", "steps"}
        or not records
    ):
        raise ValueError("Invalid append reader proof inputs")
    by_step: dict[str, dict[str, str]] = {}
    for record in records:
        append_record({}, record)
        if record["step"] in by_step:
            raise ValueError("Duplicate append record")
        by_step[record["step"]] = record
    history = source / "history"
    aliases = source / "steps"
    if (
        {path.name for path in history.iterdir() if _STEP.fullmatch(path.name)}
        != by_step.keys()
        or {path.name for path in aliases.iterdir()} != by_step.keys() | {"index.html"}
        or (history / _STORE).exists()
        or not (history / "index.html").is_file()
        or not (aliases / "index.html").is_file()
    ):
        raise ValueError("Append render and selected records differ")
    pages = []
    for step in sorted(by_step):
        if (
            not (history / step / "index.html").is_file()
            or not (aliases / step / "index.html").is_file()
        ):
            raise ValueError("Append step or compatibility alias unavailable")
        pages.extend(sorted((history / step).rglob("index.html")))
    original = {
        path.relative_to(source).as_posix(): path.stat().st_size
        for path in source.rglob("*")
        if path.is_file()
    }
    selected = {path.relative_to(source).as_posix() for path in pages}
    shutil.copytree(source, target)
    store = target / "history" / _STORE
    store.mkdir()
    loader_name = write_loader(store, loader)
    prefix = "dev/" if lane == "dev" else ""
    entry_bytes = 0
    root = f"https://github.com/{repository}"
    for page in pages:
        relative = page.relative_to(source).as_posix()
        record = by_step[relative.split("/")[1]]
        links = (
            f"{root}/tree/{record['source']}",
            f"{root}/tree/{record['evidence']}",
            f"{root}/commit/{record['snapshot']}",
        )
        if inline:
            entry = write_inline_entry(
                page.read_bytes(),
                prefix + relative,
                store_route=prefix + "history/" + _STORE,
                loader_name=loader_name,
                repository=repository,
                archive_links=links,
            )
        else:
            entry = write_entry(
                page.read_bytes(),
                store,
                prefix + relative,
                store_route=prefix + "history/" + _STORE,
                loader_name=loader_name,
                fallback="",
                archive_links=links,
            )
        (target / relative).write_bytes(entry)
        entry_bytes += len(entry)
    for path in original.keys() - selected:
        if (source / path).read_bytes() != (target / path).read_bytes():
            raise ValueError("Append proof changed nonselected content")
    objects = list(store.glob("*.bin"))
    object_bytes = sum(path.stat().st_size for path in objects)
    loader_bytes = (store / loader_name).stat().st_size
    after = {
        path.relative_to(target).as_posix(): path.stat().st_size
        for path in target.rglob("*")
        if path.is_file()
    }
    store_paths = {path.relative_to(target).as_posix() for path in store.iterdir()}
    if after.keys() != original.keys() | store_paths:
        raise ValueError("Append proof changed route inventory")
    before_bytes = sum(original.values())
    original_pages = sum(original[path] for path in selected)
    after_bytes = sum(after.values())
    if after_bytes != (
        before_bytes - original_pages + entry_bytes + object_bytes + loader_bytes
    ):
        raise ValueError("Append reader byte accounting differs")
    return {
        "lane": lane,
        "representation": "inline-gzip" if inline else "external-gzip",
        "records": records,
        "pages": len(selected),
        "original_bytes": before_bytes,
        "preview_bytes": after_bytes,
        "original_selected_bytes": original_pages,
        "entry_bytes": entry_bytes,
        "objects": len(objects),
        "object_bytes": object_bytes,
        "loader_bytes": loader_bytes,
        "static_paths": len(original.keys() - selected),
        "publication_authorized": False,
    }


def main() -> None:
    """Prepare a separate read-only append browser artifact."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--loader", type=Path, required=True)
    parser.add_argument("--lane", choices=("main", "dev"), required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--records", type=Path, required=True)
    parser.add_argument("--inline", action="store_true")
    args = parser.parse_args()
    records = json.loads(args.records.read_text(encoding="utf-8"))
    if isinstance(records, dict):
        records = [records]
    if args.output.exists() or args.output.is_symlink():
        raise ValueError("Append proof destination already exists")
    report = prepare_append_preview(
        args.source,
        args.output / "public",
        args.loader,
        lane=args.lane,
        repository=args.repository,
        records=records,
        inline=args.inline,
    )
    (args.output / "report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print("Compressed archive append proof: " + json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
