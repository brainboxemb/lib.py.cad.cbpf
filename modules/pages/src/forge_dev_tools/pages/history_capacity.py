"""Compose and measure a read-only history migration pilot against all lanes."""

import argparse
import json
import os
import subprocess
from pathlib import Path

from forge_dev_tools.pages import history_publish, publish
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs, stage
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_verify import _compare_legacy_routes
from forge_dev_tools.pages.hosting import _measure_tree

_INDEX = b".forge-history-records.json"
_RECEIPT = b".forge-history-migration.json"
_TARGET = "refs/heads/gh-pages"


def verify_capacity_pilot(
    repo: Path, repository: str, proofs: Path, output: Path
) -> None:
    """Compose the two proven S40 replacements without moving any Git ref."""
    if output.exists():
        raise ValueError("Capacity proof destination already exists")
    observed = remote_refs(repo, (_TARGET,))
    published = observed[_TARGET]
    if published is None:
        raise ValueError("Published site unavailable")
    fetch_tips(repo, observed)
    baseline_tree = _git(repo, "rev-parse", f"{published}^{{tree}}")
    inventory = json.loads(
        subprocess.check_output(
            [
                "gh",
                "api",
                f"repos/{repository}/git/trees/{baseline_tree}?recursive=1",
            ],
            text=True,
        )
    )
    before, before_count, before_lanes = _measure_tree(inventory)
    if inventory["sha"] != baseline_tree:
        raise ValueError("Published tree inventory identity differs")
    known = _known_sizes(repo, baseline_tree, inventory)
    candidate = baseline_tree
    receipts = {}
    reader = GitSource(repo)
    for lane, name in (("main", "source-only"), ("dev", "legacy")):
        proof = proofs / name
        receipt = json.loads((proof / "proof.json").read_text(encoding="utf-8"))
        step = "step0040"
        records = history_publish.read_history_records(repo, published, lane)
        if (
            receipt["published_sha"] != published
            or receipt["lane"] != lane
            or receipt["record"] != records[step]
        ):
            raise ValueError("Render proof does not match the published record")
        prefix = ("dev/" if lane == "dev" else "") + f"history/{step}/"
        rendered = proof / "render/public"
        folder = rendered / "history" / step
        measured = _compare_legacy_routes(reader, published, prefix, folder)
        if measured != (
            receipt["old_bytes"],
            receipt["new_bytes"],
            receipt["routes"],
        ):
            raise ValueError("Render proof byte or route counts differ")
        delta = stage(repo, rendered, None, "validation-only compact history")
        candidate = _compose_replacement(
            repo, candidate, published, lane, delta, receipt
        )
        receipts[lane] = receipt

    changed = _git(repo, "diff", "--name-only", "--no-renames", published, candidate)
    for path in changed.splitlines():
        relative = path.removeprefix("dev/")
        if relative not in {
            "history/.forge-history-records.json",
            "history/.forge-history-migration.json",
        } and not relative.startswith(
            ("history/step0040/", "history/css/", "history/js/")
        ):
            raise ValueError(f"Capacity pilot changed an unrelated path: {path}")
    after, after_count, after_lanes = _measure_tree(
        _candidate_inventory(repo, candidate, known)
    )
    output.mkdir(parents=True)
    (output / "candidate.json").write_text(
        json.dumps(
            {
                "published_sha": published,
                "published_tree": baseline_tree,
                "candidate_tree": candidate,
                "before_bytes": before,
                "after_bytes": after,
                "before_files": before_count,
                "after_files": after_count,
                "before_lanes": before_lanes,
                "after_lanes": after_lanes,
                "receipts": receipts,
                "changed_paths": changed.splitlines(),
                "capacity_target_met": after <= 900_000_000,
                "publication_authorized": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        f"Complete read-only candidate: {before:,} -> {after:,} bytes; "
        f"{before_count:,} -> {after_count:,} paths; "
        f"tree {candidate}; no publication performed.",
        flush=True,
    )


def main() -> None:
    """Run the bounded full-tree capacity proof."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--proofs", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    verify_capacity_pilot(
        args.root.resolve(),
        args.repository,
        args.proofs.resolve(),
        args.output.resolve(),
    )


def _compose_replacement(
    repo: Path,
    parent: str,
    published: str,
    lane: str,
    delta: str,
    receipt: dict,
) -> str:
    """Preserve every other tree and retain original legacy identity."""
    return _compose_replacements(repo, parent, published, lane, delta, [receipt])


def _compose_replacements(
    repo: Path,
    parent: str,
    published: str,
    lane: str,
    delta: str,
    receipts: list[dict],
) -> str:
    """Compose a verified batch, with original records retained in the receipt."""
    records = history_publish.read_history_records(repo, parent, lane)
    names = {receipt["record"]["step"].encode() for receipt in receipts}
    if not names or len(names) != len(receipts):
        raise ValueError("Invalid replacement inventory")
    previous = publish._tree_entries(repo, parent)
    current, history = publish._split_history(repo, parent, previous, lane)
    old = publish._tree_entries(repo, history_publish._tree_id(history[b"history"]))
    new = publish._tree_entries(repo, f"{delta}:history")
    if {name for name in new if name.decode() in records} != names:
        raise ValueError("Staged replacement inventory differs")
    migrations = []
    for receipt in receipts:
        original = receipt["record"]
        step = original["step"]
        name = step.encode()
        if records.get(step) != original or receipt["published_sha"] != published:
            raise ValueError("Replacement does not match the published record")
        old_tree = history_publish._tree_id(old[name])
        new_tree = history_publish._tree_id(new[name])
        if (
            publish._tree_entries(repo, old_tree, recursive=True).keys()
            != publish._tree_entries(repo, new_tree, recursive=True).keys()
        ):
            raise ValueError("Capacity pilot changed the exact step path inventory")
        old[name] = new[name]
        updated = (
            {**original, "history_tree": new_tree}
            if original.get("legacy") is True
            else original
        )
        records[step] = updated
        migrations.append(
            {
                "published_sha": published,
                "original_record": original,
                "candidate_record": updated,
                "original_tree": old_tree,
                "candidate_tree": new_tree,
                "render_proof": receipt,
            }
        )
    for asset in (b"css", b"js"):
        if asset in new:
            old[asset] = (
                history_publish._merge_asset(repo, asset, old[asset], new[asset])
                if asset in old
                else new[asset]
            )
    for asset in new.keys() - names - {b"css", b"js", b"index.html", b"sitemap.xml"}:
        if asset in {b"404.html", b"categories", b"tags"}:
            continue
        if new[asset] != old.get(asset):
            raise ValueError(f"Unreviewed shared History asset: {asset!r}")
     old[_INDEX] = history_publish._write_blob(
        repo, _INDEX, (json.dumps(records, sort_keys=True) + "\n").encode()
    )
    if _RECEIPT in old:
        raise ValueError("Existing migration receipt requires separate review")
    migration = (
        migrations[0]
        if len(migrations) == 1
        else {"published_sha": published, "replacements": migrations}
    )
    old[_RECEIPT] = history_publish._write_blob(
        repo, _RECEIPT, (json.dumps(migration, sort_keys=True) + "\n").encode()
    )
    history[b"history"] = history_publish._tree_entry(
        b"history", publish._write_tree(repo, old)
    )
    lane_tree = publish._write_tree(repo, {**current, **history})
    combined = publish._write_tree(
        repo, publish._replace_lane_entries(repo, previous, lane_tree, lane)
    )
    if history_publish.read_history_records(repo, combined, lane) != records:
        raise ValueError("Candidate history records differ")
    return combined


def _blob_entries(repo: Path, tree: str) -> dict[str, tuple[str, str]]:
    entries = {}
    for path, entry in publish._tree_entries(repo, tree, recursive=True).items():
        mode, kind, sha = entry.split(b"\t", 1)[0].decode().split()
        if kind != "blob" or mode not in {"100644", "100755"}:
            raise ValueError("Unexpected candidate file type")
        entries[path.decode("utf-8")] = (mode, sha)
    return entries


def _known_sizes(repo: Path, tree: str, inventory: dict) -> dict[str, int]:
    """Bind the remote sizes to the exact local tree without fetching old blobs."""
    entries = {}
    sizes: dict[str, int] = {}
    for row in inventory["tree"]:
        if row["type"] != "blob":
            continue
        sha, size = row["sha"], row["size"]
        if sha in sizes and sizes[sha] != size:
            raise ValueError("Conflicting size for identical published blob")
        sizes[sha] = size
        entries[row["path"]] = (row["mode"], sha)
    if entries != _blob_entries(repo, tree):
        raise ValueError("Published path inventory differs from local Git tree")
    return sizes


def _candidate_inventory(repo: Path, tree: str, known: dict[str, int]) -> dict:
    entries = _blob_entries(repo, tree)
    sizes = dict(known)
    missing = {sha for _, sha in entries.values()} - sizes.keys()
    if missing:
        raw = subprocess.check_output(
            [
                "git",
                "cat-file",
                "--batch-check=%(objectname) %(objecttype) %(objectsize)",
            ],
            cwd=repo,
            input="\n".join(sorted(missing)) + "\n",
            text=True,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
        )
        for line in raw.splitlines():
            sha, kind, size = line.split()
            if sha not in missing or kind != "blob" or sha in sizes:
                raise ValueError("Unexpected candidate blob metadata")
            sizes[sha] = int(size)
        if missing - sizes.keys():
            raise ValueError("Incomplete candidate size inventory")
    return {
        "sha": tree,
        "truncated": False,
        "tree": [
            {
                "path": path,
                "type": "blob",
                "mode": mode,
                "sha": sha,
                "size": sizes[sha],
            }
            for path, (mode, sha) in entries.items()
        ],
    }


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
