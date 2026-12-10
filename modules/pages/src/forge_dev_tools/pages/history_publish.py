"""Compose a history-only Git update without reading old step blobs."""

import json
import os
import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree

from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)
from forge_dev_tools.pages.history_projection import append_record, fill_records
from forge_dev_tools.pages.publish import (
    _replace_lane_entries,
    _split_history,
    _tree_entries,
    _write_tree,
)

_INDEX = b".forge-history-records.json"
_STEP = re.compile(rb"step[0-9]{4}")
_SITEMAP = b"sitemap.xml"
_OVERVIEW = b"index.html"
# These are shared generated pages, not step evidence. Retain the old versions.
_RETAIN = {b"404.html", b"categories", b"tags"}
_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def publish_append(
    repo: Path,
    rendered: Path,
    lane: str,
    record: dict[str, str],
    expected_history: tuple[str, str],
) -> bool:
    """Publish a trusted history-only render against the captured history lease.

    The caller must capture the history/steps trees before rendering the
    overview. A changed history requires recomposition, but a disjoint
    current publication can be retried against the new Pages parent.
    """
    return _publish_records(
        repo, rendered, lane, [record], expected_history, fill=False
    )


def publish_stable_fill(
    repo: Path,
    rendered: Path,
    additions: list[dict[str, str]],
    expected_history: tuple[str, str],
) -> bool:
    """Publish a complete Stable gap repair under the existing history lease."""
    return _publish_records(
        repo, rendered, "main", additions, expected_history, fill=True
    )


def _publish_records(repo, rendered, lane, additions, expected_history, *, fill):
    """Publish only history changes against the captured lease."""
    if lane not in {"main", "dev"} or not additions or (fill and lane != "main"):
        raise ValueError("Invalid history lane or additions")
    for record in additions:
        append_record({}, record)
    if len(expected_history) != 2 or not all(
        re.fullmatch(r"[0-9a-f]{40}", sha) for sha in expected_history
    ):
        raise ValueError("Invalid history lease")
    target = "refs/heads/gh-pages"
    tags = {
        f"refs/tags/snapshot/{record['step']}": record["snapshot"]
        for record in additions
    }
    delta = stage(repo, rendered, None, "pages: stage history steps")
    for _ in range(3):
        if remote_refs(repo, tuple(tags)) != tags:
            raise RuntimeError("Accepted snapshot tag moved or is missing")
        observed = remote_refs(repo, (target,))
        parent = observed[target]
        if parent is None:
            raise RuntimeError("History bootstrap required")
        try:
            fetch_tips(repo, observed)
        except RuntimeError:
            if remote_refs(repo, (target,)) != observed:
                continue
            raise
        actual = history_identity(repo, parent, lane)
        if actual != expected_history:
            raise RuntimeError("History moved; recompose the overview")
        combined = (
            compose_stable_fill(repo, parent, delta, additions)
            if fill
            else compose_append(repo, parent, lane, delta, additions[0])
        )
        if combined == _git(repo, "rev-parse", f"{parent}^{{tree}}"):
            return False
        env = {
            **os.environ,
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
        }
        commit = subprocess.check_output(
            [
                "git",
                "commit-tree",
                combined,
                "-p",
                parent,
                "-m",
                f"pages: update {lane} history ({len(additions)} steps)",
            ],
            cwd=repo,
            env=env,
            text=True,
        ).strip()
        if remote_refs(repo, tuple(tags)) != tags:
            raise RuntimeError("Accepted snapshot tag moved before publication")
        try:
            return push_snapshots(repo, observed, {target: commit})
        except (RuntimeError, subprocess.CalledProcessError):
            if remote_refs(repo, (target,)) == observed:
                raise
    raise RuntimeError("Pages target moved repeatedly; retry history append")


def history_identity(repo: Path, parent: str, lane: str) -> tuple[str, str]:
    """Capture only the two history-owned Git trees of a published lane."""
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    _, history = _split_history(repo, parent, _tree_entries(repo, parent), lane)
    return _tree_id(history[b"history"]), _tree_id(history[b"steps"])


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def compose_append(
    repo: Path,
    parent: str,
    lane: str,
    delta: str,
    record: dict[str, str],
) -> str:
    """Return a complete Pages tree with one additional historical step.

    The published index must have been bootstrapped explicitly. Prior step
    and redirect entries are retained by object identity. The caller must
    still enforce the captured history lease and exact archive authority
    before pushing this tree.
    """
    return _compose_records(repo, parent, lane, delta, [record], fill=False)


def compose_stable_fill(
    repo: Path, parent: str, delta: str, additions: list[dict[str, str]]
) -> str:
    """Add missing stable step trees, preserving existing objects exactly."""
    return _compose_records(repo, parent, "main", delta, additions, fill=True)


def _compose_records(repo, parent, lane, delta, additions, *, fill):
    """Share tree composition for ordinary append and stable backfill."""
    if lane not in {"main", "dev"} or not additions or (fill and lane != "main"):
        raise ValueError("Invalid history lane or additions")
    previous = _tree_entries(repo, parent)
    current, history = _split_history(repo, parent, previous, lane)
    old = _tree_entries(repo, _tree_id(history[b"history"]))
    old_alias = _tree_entries(repo, _tree_id(history[b"steps"]))
    records = _validated_records(repo, old, old_alias)
    updated = (
        fill_records(records, additions)
        if fill
        else append_record(records, additions[0], contiguous=lane == "dev")
    )
    if updated is records:
        return _write_tree(repo, previous)
    steps = {step.encode() for step in set(updated) - set(records)}
    staged = _tree_entries(repo, delta)
    if set(staged) != {b"history", b"steps"}:
        raise ValueError("History append contains another publication scope")
    new = _tree_entries(repo, _tree_id(staged[b"history"]))
    new_alias = _tree_entries(repo, _tree_id(staged[b"steps"]))
    if (
        {name for name in new if _STEP.fullmatch(name)} != steps
        or set(new_alias) != steps | {_OVERVIEW}
        or _INDEX in new
        or _OVERVIEW not in new
        or _OVERVIEW not in old
        or _OVERVIEW not in old_alias
    ):
        raise ValueError("Expected new steps, overview and compatibility aliases")
    # Ensure both rendered step trees exist, rather than accepting arbitrary blobs.
    for step in steps:
        for entry in (new[step], new_alias[step]):
            if not entry.startswith(b"040000 tree "):
                raise ValueError("History step output must be a Git tree")

    result = dict(old)
    for name, entry in new.items():
        if name == _SITEMAP and name in old:
            result[name] = _merge_sitemaps(repo, old[name], entry)
        elif name == _OVERVIEW or name not in old:
            result[name] = entry
        elif name in _RETAIN:
            continue
        else:
            result[name] = _merge_asset(repo, name, old[name], entry)
    result[_INDEX] = _write_blob(
        repo, _INDEX, (json.dumps(updated, sort_keys=True) + "\n").encode()
    )
    for step in steps:
        old_alias[step] = new_alias[step]
    history[b"history"] = _tree_entry(b"history", _write_tree(repo, result))
    history[b"steps"] = _tree_entry(b"steps", _write_tree(repo, old_alias))
    combined_lane = _write_tree(repo, {**current, **history})
    return _write_tree(repo, _replace_lane_entries(repo, previous, combined_lane, lane))


def read_history_records(
    repo: Path, parent: str, lane: str
) -> dict[str, dict[str, str]]:
    """Read the compact published index and validate it against both tree roots."""
    history, aliases = history_identity(repo, parent, lane)
    return _validated_records(
        repo, _tree_entries(repo, history), _tree_entries(repo, aliases)
    )


def _validated_records(
    repo: Path, old: dict[bytes, bytes], old_alias: dict[bytes, bytes]
) -> dict[str, dict[str, str]]:
    if _INDEX not in old:
        raise RuntimeError("History record index bootstrap required")
    records = json.loads(_blob(repo, old[_INDEX]))
    if not isinstance(records, dict):
        raise ValueError("Invalid published history record index")
    existing = {name.decode() for name in old if _STEP.fullmatch(name)}
    aliases = {name.decode() for name in old_alias if _STEP.fullmatch(name)}
    if existing != set(records) or existing != aliases:
        raise ValueError("History index and step trees disagree")
    for name, old_record in records.items():
        if not isinstance(old_record, dict):
            raise ValueError("Invalid history record identity")
        if old_record.get("legacy") is True and (
            old_record.get("history_tree") != _tree_id(old[name.encode()])
            or old_record.get("redirect_tree") != _tree_id(old_alias[name.encode()])
        ):
            raise ValueError(f"Migrated historical step tree differs: {name}")
    for name, row in records.items():
        if not isinstance(row, dict) or row.get("step") != name:
            raise ValueError("Invalid history record identity")
        if row.get("legacy") is True:
            if (
                set(row) != {"step", "row", "legacy", "history_tree", "redirect_tree"}
                or not isinstance(row.get("row"), str)
                or "\n" in row["row"]
            ):
                raise ValueError("Invalid migrated history record")
        else:
            append_record({}, row)
    return records


def _tree_id(entry: bytes) -> str:
    header = entry.split(b"\t", 1)[0].split()
    if header[:2] != [b"040000", b"tree"]:
        raise ValueError("Expected history Git tree")
    return header[2].decode()


def _tree_entry(name: bytes, identity: str) -> bytes:
    return b"040000 tree " + identity.encode() + b"\t" + name + b"\0"


def _blob(repo: Path, entry: bytes) -> bytes:
    header = entry.split(b"\t", 1)[0].split()
    if header[:2] != [b"100644", b"blob"]:
        raise ValueError("Expected history Git blob")
    return subprocess.check_output(["git", "cat-file", "blob", header[2]], cwd=repo)


def _write_blob(repo: Path, name: bytes, data: bytes) -> bytes:
    identity = subprocess.check_output(
        ["git", "hash-object", "-w", "--stdin"], cwd=repo, input=data
    ).strip()
    return b"100644 blob " + identity + b"\t" + name + b"\0"


def _merge_asset(repo: Path, name: bytes, old: bytes, new: bytes) -> bytes:
    """Append fingerprinted assets; reject replacement of an existing asset."""
    if old == new:
        return old
    if not (old.startswith(b"040000 tree ") and new.startswith(b"040000 tree ")):
        raise ValueError(f"History asset conflict: {name.decode(errors='replace')}")
    entries = _tree_entries(repo, _tree_id(old))
    for child, entry in _tree_entries(repo, _tree_id(new)).items():
        if child in entries:
            entries[child] = _merge_asset(repo, child, entries[child], entry)
        else:
            entries[child] = entry
    return _tree_entry(name, _write_tree(repo, entries))


def _merge_sitemaps(repo: Path, old: bytes, new: bytes) -> bytes:
    """Keep existing URLs and append only URLs emitted by the new render."""
    prior = ElementTree.fromstring(_blob(repo, old))
    added = ElementTree.fromstring(_blob(repo, new))
    if prior.tag != _NS + "urlset" or added.tag != prior.tag:
        raise ValueError("Invalid historical sitemap")
    seen: set[str] = set()
    for root in (prior, added):
        for url in list(root):
            loc = url.findtext(_NS + "loc")
            if url.tag != _NS + "url" or not loc:
                raise ValueError("Invalid historical sitemap URL")
            if root is prior:
                if loc in seen:
                    raise ValueError("Duplicate historical sitemap URL")
                seen.add(loc)
            elif loc not in seen:
                prior.append(url)
                seen.add(loc)
    data = ElementTree.tostring(prior, encoding="utf-8", xml_declaration=True)
    return _write_blob(repo, _SITEMAP, data)
