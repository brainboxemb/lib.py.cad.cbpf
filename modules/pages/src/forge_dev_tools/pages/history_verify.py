"""Prove the incremental migration against existing published Git trees, read-only."""

import argparse
import subprocess
from pathlib import Path

from forge_dev_tools.archive import PARKED_STEPS
from forge_dev_tools.pages.git_snapshot import fetch_tips, remote_refs, stage
from forge_dev_tools.pages.history_bootstrap import bootstrap_index
from forge_dev_tools.pages.history_publish import (
    compose_append,
    history_identity,
    read_history_records,
)
from forge_dev_tools.pages.history_render import render_append
from forge_dev_tools.pages.publish import _tree_entries

_TARGET = "refs/heads/gh-pages"


def verify_published_history(
    repo: Path, site: Path, scratch: Path, lane: str
) -> None:
    """Validate bootstrap and one synthetic append without pushing any refs."""
    if lane not in {"main", "dev"} or scratch.exists():
        raise ValueError("Invalid history validation destination")
    observed = remote_refs(repo, (_TARGET,))
    parent = observed[_TARGET]
    if parent is None:
        raise RuntimeError("Published history unavailable")
    fetch_tips(repo, observed)
    prefix = "dev/" if lane == "dev" else ""
    bootstrap = bootstrap_index(repo, parent, lane)
    paths = _git(repo, "diff", "--name-only", "--no-renames", parent, bootstrap)
    if paths not in ("", prefix + "history/.forge-history-records.json"):
        raise ValueError(f"History bootstrap modified existing output: {paths}")
    records = read_history_records(repo, bootstrap, lane)
    if not records:
        raise ValueError("Existing history index is empty")
    history, aliases = history_identity(repo, bootstrap, lane)
    old_steps = {
        route: {
            name: entry
            for name, entry in _tree_entries(repo, revision).items()
            if name.decode() in records
        }
        for route, revision in (("history", history), ("steps", aliases))
    }
    number = int(max(records)[4:]) + 1
    while f"step{number:04d}" in PARKED_STEPS:
        number += 1
    step = f"step{number:04d}"
    projection = scratch / "projection"
    page = projection / "content" / step / "_index.md"
    page.parent.mkdir(parents=True)
    page.write_text(
        f'---\ntitle: "{step}"\n---\n\nSynthetic history validation.\n',
        encoding="utf-8",
    )
    record = {
        "step": step,
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Synthetic qualification | passed | 1 | 0 | 0",
    }
    build = scratch / "render"
    render_append(site, projection, build, lane, records, record)
    delta = stage(repo, build / "public", None, "validation only")
    combined = compose_append(repo, bootstrap, lane, delta, record)
    after = read_history_records(repo, combined, lane)
    if after != {**records, step: record}:
        raise ValueError("History append changed existing index records")
    for route, old in old_steps.items():
        new = _tree_entries(repo, f"{combined}:{prefix}{route}")
        if any(new.get(name) != entry for name, entry in old.items()):
            raise ValueError(f"History append changed existing {route} step trees")
        if step.encode() not in new:
            raise ValueError(f"Missing newly appended {route} step")
    changed = _git(repo, "diff", "--name-only", "--no-renames", bootstrap, combined)
    if any(
        not path.startswith((prefix + "history/", prefix + "steps/"))
        for path in changed.splitlines()
    ):
        raise ValueError("History append modified current publication")
    if compose_append(repo, combined, lane, delta, record) != combined:
        raise ValueError("History append is not idempotent")
    print(
        f"{lane}: {len(records)} old step trees and redirects preserved; "
        f"one synthetic {step} appended; no publication performed.",
        flush=True,
    )


def main() -> None:
    """Run the read-only migration and append qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--lane", choices=("main", "dev"), required=True)
    args = parser.parse_args()
    verify_published_history(
        args.root.resolve(), args.site.resolve(), args.scratch.resolve(), args.lane
    )


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
