"""Compose a complete read-only compressed HTML candidate from published History."""

import argparse
import hashlib
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from forge_dev_tools.pages import history_capacity, history_publish, publish
from forge_dev_tools.pages.evidence_fetch import prefetch_blobs
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs, stage
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_inline import write_inline_entry
from forge_dev_tools.pages.history_preview import write_gzip_entry, write_loader
from forge_dev_tools.pages.hosting import _measure_tree

_TARGET = "refs/heads/gh-pages"
_STORE = "_history_storage"
_STEP_PATH = re.compile(r"(dev/)?history/(step[0-9]{4})/(.+)")


def verify_gzip_candidate(
    repo: Path, repository: str, loader: Path, output: Path, *, inline: bool = False
) -> None:
    """Measure a complete candidate Git tree without updating any remote ref."""
    if output.exists():
        raise ValueError("Invalid gzip candidate report destination")
    observed = remote_refs(repo, (_TARGET,))
    published = observed[_TARGET]
    if published is None:
        raise ValueError("Published History unavailable")
    fetch_tips(repo, observed)
    reader = GitSource(repo)
    baseline = reader.root_tree(published)
    if baseline is None:
        raise ValueError("Published tree unavailable")
    inventory = json.loads(
        subprocess.check_output(
            ["gh", "api", f"repos/{repository}/git/trees/{baseline}?recursive=1"],
            text=True,
        )
    )
    before, before_count, before_lanes = _measure_tree(inventory)
    if inventory["sha"] != baseline:
        raise ValueError("Published tree inventory identity differs")
    known = history_capacity._known_sizes(repo, baseline, inventory)
    candidate, report = compose_gzip_candidate(
        repo, published, repository, loader, inline=inline
    )
    after, after_count, after_lanes = _measure_tree(
        history_capacity._candidate_inventory(repo, candidate, known)
    )
    current = remote_refs(repo, (_TARGET,))[_TARGET]
    report.update(
        {
            "published_sha": published,
            "published_tree": baseline,
            "candidate_tree": candidate,
            "current_published_sha": current,
            "baseline_current": current == published,
            "before_bytes": before,
            "after_bytes": after,
            "before_files": before_count,
            "after_files": after_count,
            "before_lanes": before_lanes,
            "after_lanes": after_lanes,
            "capacity_target_met": after <= 900_000_000,
            "browser_qualification_complete": False,
            "publication_authorized": False,
        }
    )
    output.mkdir(parents=True)
    (output / "candidate.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Complete {report['representation']} candidate (not published): "
        f"{before:,} -> {after:,} bytes; "
        f"{before_count:,} -> {after_count:,} paths; "
        f"{report['pages']:,} exact History pages; tree {candidate}",
        flush=True,
    )


def compose_gzip_candidate(
    repo: Path, published: str, repository: str, loader: Path, *, inline: bool = False
) -> tuple[str, dict]:
    """Reuse the existing History replacement proof for exact original pages."""
    if not re.fullmatch(r"[a-f0-9]{40}", published) or not re.fullmatch(
        r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", repository
    ):
        raise ValueError("Invalid published identity")
    reader = GitSource(repo)
    baseline = reader.root_tree(published)
    if baseline is None:
        raise ValueError("Published tree unavailable")
    old = history_capacity._blob_entries(repo, baseline)
    if any(
        path.startswith((f"history/{_STORE}/", f"dev/history/{_STORE}/"))
        for path in old
    ):
        raise ValueError("Existing shared store requires separate review")
    indexes = {
        lane: history_publish.read_history_records(repo, published, lane)
        for lane in ("main", "dev")
    }
    groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for path in old:
        match = _STEP_PATH.fullmatch(path)
        if match:
            lane = "dev" if match[1] else "main"
            groups[lane, match[2]].append(path)
    if set(groups) != {
        (lane, step) for lane, records in indexes.items() for step in records
    }:
        raise ValueError("Published step path and record inventories differ")
    candidate = baseline
    expected: dict[str, tuple[str, str]] = {}
    details: dict[str, dict] = {}
    preserved: set[str] = set()
    object_count = object_bytes = loader_bytes = 0
    with TemporaryDirectory(prefix="history-gzip-candidate-") as directory:
        work = Path(directory)
        for lane, records in indexes.items():
            staged = work / lane / "entries"
            storage = work / lane / "storage"
            store = storage / _STORE
            store.mkdir(parents=True)
            loader_name = write_loader(store, loader)
            prefix = "dev/" if lane == "dev" else ""
            store_route = prefix + "history/" + _STORE
            receipts = []
            for step, record in sorted(records.items()):
                paths = sorted(groups[lane, step])
                identities = sorted({old[path][1] for path in paths})
                for start in range(0, len(identities), 256):
                    prefetch_blobs(repo, identities[start : start + 256])
                old_bytes = new_bytes = pages = 0
                for path in paths:
                    raw = reader.read_bytes(published, path)
                    if old[path][0] != "100644" or _blob_sha(raw) != old[path][1]:
                        raise ValueError("Published step blob identity differs")
                    result = raw
                    if path.endswith("/index.html"):
                        if inline:
                            result = write_inline_entry(
                                raw,
                                path,
                                store_route=store_route,
                                loader_name=loader_name,
                                repository=repository,
                                published=published,
                            )
                        else:
                            result = write_gzip_entry(
                                raw,
                                store,
                                path,
                                store_route=store_route,
                                loader_name=loader_name,
                                repository=repository,
                                published=published,
                            )
                        pages += 1
                        expected[path] = ("100644", _blob_sha(result))
                    else:
                        preserved.add(path)
                    relative = path.removeprefix("dev/") if lane == "dev" else path
                    target = staged / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(result)
                    old_bytes += len(raw)
                    new_bytes += len(result)
                if not pages:
                    raise ValueError("Published History record has no HTML page")
                receipt = {
                    "published_sha": published,
                    "lane": lane,
                    "record": record,
                    "method": "inline-gzip-entry" if inline else "exact-gzip-entry",
                    "old_bytes": old_bytes,
                    "new_bytes": new_bytes,
                    "routes": pages,
                }
                receipts.append(receipt)
                details[f"{lane}/{step}"] = receipt
            delta = stage(repo, staged, None, "validation-only exact gzip entries")
            candidate = history_capacity._compose_replacements(
                repo, candidate, published, lane, delta, receipts
            )
            print(f"{lane}: {len(receipts)} records reconstructed", flush=True)
            for object_path in sorted(store.iterdir()):
                expected[f"{store_route}/{object_path.name}"] = (
                    "100644",
                    _blob_sha(object_path.read_bytes()),
                )
            object_files = list(store.glob("*.bin"))
            object_count += len(object_files)
            object_bytes += sum(path.stat().st_size for path in object_files)
            loader_bytes += (store / loader_name).stat().st_size
            delta = stage(repo, storage, None, "validation-only lane History objects")
            candidate = _attach_storage(repo, candidate, lane, delta)
    after = history_capacity._blob_entries(repo, candidate)
    if any(after.get(path) != identity for path, identity in expected.items()):
        raise ValueError("Staged gzip object or route identity differs")
    if any(after.get(path) != old[path] for path in preserved):
        raise ValueError("Non-HTML step path changed")
    allowed_indexes = {
        prefix + "history/" + name
        for prefix in ("", "dev/")
        for name in (".forge-history-records.json", ".forge-history-migration.json")
    }
    for path, identity in old.items():
        if path not in expected and path not in allowed_indexes:
            if after.get(path) != identity:
                raise ValueError(f"Unrelated published path changed: {path}")
    if (
        not old.keys() <= after.keys()
        or after.keys() - old.keys() - allowed_indexes - expected.keys()
    ):
        raise ValueError("Unexpected candidate path inventory")
    for lane, records in indexes.items():
        actual = history_publish.read_history_records(repo, candidate, lane)
        if actual.keys() != records.keys():
            raise ValueError("Candidate History record inventory differs")
        for step, record in records.items():
            current = actual[step]
            if record.get("legacy") is True:
                current = {**current, "history_tree": record["history_tree"]}
            if current != record:
                raise ValueError("Candidate qualification or evidence identity differs")
    return candidate, {
        "records": len(details),
        "pages": sum(item["routes"] for item in details.values()),
        "original_step_bytes": sum(item["old_bytes"] for item in details.values()),
        "entry_step_bytes": sum(item["new_bytes"] for item in details.values()),
        "objects": object_count,
        "storage_ownership": "per-lane History",
        "representation": "inline-gzip" if inline else "external-gzip",
        "object_bytes": object_bytes,
        "loader_bytes": loader_bytes,
        "details": details,
    }


def _attach_storage(repo: Path, parent: str, lane: str, delta: str) -> str:
    """Place immutable assets inside the existing History-owned tree."""
    previous = publish._tree_entries(repo, parent)
    current, history = publish._split_history(repo, parent, previous, lane)
    entries = publish._tree_entries(repo, history_publish._tree_id(history[b"history"]))
    name = _STORE.encode()
    if name in entries:
        raise ValueError("Existing History object store requires separate review")
    entries[name] = publish._tree_entries(repo, delta)[name]
    history[b"history"] = history_publish._tree_entry(
        b"history", publish._write_tree(repo, entries)
    )
    lane_tree = publish._write_tree(repo, {**current, **history})
    return publish._write_tree(
        repo, publish._replace_lane_entries(repo, previous, lane_tree, lane)
    )


def _blob_sha(raw: bytes) -> str:
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def main() -> None:
    """Run the explicit, non-publishing complete-site gzip experiment."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--loader", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--inline", action="store_true")
    args = parser.parse_args()
    verify_gzip_candidate(
        args.root.resolve(),
        args.repository,
        args.loader.resolve(),
        args.output.resolve(),
        inline=args.inline,
    )


if __name__ == "__main__":
    main()
