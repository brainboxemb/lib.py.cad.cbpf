"""Refresh stable/development document branches from trusted source and evidence."""

import argparse
import json
import re
import tempfile
from pathlib import Path

from forge_dev_tools.pages.doc_projection import project_lane
from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.lane_identity import PERMANENT_LANES as LANES
from forge_dev_tools.pages.prepare_checkout import prepare_checkout

INPUTS = tuple(
    f"refs/heads/{name}" for name in ("main", "dev", "build/main", "build/dev")
)
TARGETS = tuple(f"refs/heads/doc/{lane}" for lane in LANES)


def main() -> None:
    """Refresh only missing or stale stable/development document projections."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--lane", choices=LANES)
    parser.add_argument("--projection", type=Path)
    parser.add_argument("--current-only", action="store_true")
    args = parser.parse_args()
    if args.current_only and not args.lane:
        parser.error("--current-only requires --lane")
    if args.lane:
        if args.projection is None:
            parser.error("--lane requires --projection")
        source, revision = accept_projection(
            args.root,
            args.repository,
            args.lane,
            args.projection,
            current_only=args.current_only,
        )
        print(json.dumps({"source_sha": source, "doc_sha": revision}))
        return
    if args.projection is not None:
        parser.error("--projection requires --lane")
    print(f"Documentation changed: {refresh(args.root, args.repository)}")


def refresh(repo: Path, repository: str) -> bool:
    """Publish complete changed projections atomically with exact input guards."""
    reader = GitSource(repo)
    observed = remote_refs(repo, INPUTS + TARGETS)
    renderer = reader.revision("HEAD")
    if renderer is None or renderer != observed[INPUTS[0]]:
        raise RuntimeError("Documentation refresh requires current trusted main")
    if observed[INPUTS[1]] is None:
        raise RuntimeError("Missing development source")
    tips = {ref: observed[ref] for ref in TARGETS}
    fetch_tips(repo, tips)
    expected = {
        lane: {
            name: observed[f"refs/heads/{name}"]
            for name in sorted({lane, "dev", f"build/{lane}"})
        }
        for lane in LANES
    }
    for inputs in expected.values():
        inputs["renderer"] = renderer

    changed = [
        lane
        for lane in LANES
        if not _matches(
            reader, tips[f"refs/heads/doc/{lane}"], repository, lane, expected[lane]
        )
    ]
    if not changed:
        if remote_refs(repo, INPUTS + TARGETS) != observed:
            raise RuntimeError("Documentation inputs moved during refresh")
        print("Documentation projections already current; no evidence fetched")
        return False

    # Only the projection producer reads the heavy source/evidence corpus.
    # The independent Pages renderer reads the resulting doc branches.
    prepare_checkout(repo, stable_only=True)
    for ref in INPUTS:
        name = ref.removeprefix("refs/heads/")
        if reader.revision(f"refs/remotes/origin/{name}") != observed[ref]:
            raise RuntimeError(f"Documentation input moved during fetch: {name}")
    commits = {}
    with tempfile.TemporaryDirectory(prefix="forge-doc-publish-") as directory:
        for lane in LANES:
            ref = f"refs/heads/doc/{lane}"
            if lane not in changed:
                parent = tips[ref]
                assert parent is not None
                commits[ref] = parent
                continue
            output = Path(directory) / lane
            manifest = project_lane(reader, repository, lane, output)
            if manifest["inputs"] != expected[lane]:
                raise RuntimeError(
                    f"Documentation projection identities differ: {lane}"
                )
            commits[ref] = stage(
                repo, output, tips[ref], f"docs: refresh {lane} projection"
            )
    if remote_refs(repo, INPUTS + TARGETS) != observed:
        raise RuntimeError("Documentation inputs moved before publication")
    return push_snapshots(repo, tips, commits)


def accept_projection(
    repo: Path,
    repository: str,
    lane: str,
    projection: Path,
    *,
    current_only: bool = False,
) -> tuple[str, str]:
    """Publish a read-only producer artifact as data, never importing its code."""
    if lane not in LANES or not projection.is_dir() or projection.is_symlink():
        raise ValueError("Invalid documentation lane artifact")
    if any(
        path.is_symlink()
        or path.name.lower() == ".git"
        or not (path.is_dir() or path.is_file())
        for path in projection.rglob("*")
    ):
        raise ValueError("Unsafe documentation artifact")
    if not {path.name for path in projection.iterdir()} <= {
        "manifest.json",
        "content",
        "history-content",
        "data",
        "source",
        "agent",
    }:
        raise ValueError("Unexpected documentation artifact root")
    manifest = json.loads((projection / "manifest.json").read_text(encoding="utf-8"))
    inputs = manifest.get("inputs")
    if (
        manifest.get("schema") != 1
        or manifest.get("kind") != "documentation-projection"
        or manifest.get("repository") != repository
        or manifest.get("lane") != lane
        or not isinstance(inputs, dict)
        or set(inputs) != {lane, f"build/{lane}", "renderer"}
        or inputs["renderer"] != inputs[lane]
        or not isinstance(inputs[lane], str)
        or not re.fullmatch(r"[a-f0-9]{40}", inputs[lane])
        or (
            inputs[f"build/{lane}"] is not None
            and not (
                isinstance(inputs[f"build/{lane}"], str)
                and re.fullmatch(r"[a-f0-9]{40}", inputs[f"build/{lane}"])
            )
        )
    ):
        raise ValueError("Invalid independent documentation manifest")
    if manifest.get("scope", "full") != ("current" if current_only else "full"):
        raise ValueError("Documentation projection scope differs")
    folder = projection / "content"
    if lane == "dev":
        folder /= "dev"
    if not (folder / "_index.md").is_file():
        raise ValueError("Missing documentation lane output")
    history = projection / "history-content"
    if current_only:
        if history.exists() or any(
            (folder / route).exists() for route in ("history", "steps")
        ):
            raise ValueError("Current projection overlaps history")
    elif not (history / lane / "_index.md").is_file():
        raise ValueError("Missing documentation lane output")
    source_refs = {
        f"refs/heads/{name}": inputs[name] for name in (lane, f"build/{lane}")
    }
    target = f"refs/heads/doc/{lane}"
    observed = remote_refs(repo, tuple(source_refs) + (target,))
    if any(observed[name] != sha for name, sha in source_refs.items()):
        raise RuntimeError("Documentation source or evidence moved")
    tips = {target: observed[target]}
    fetch_tips(repo, tips)
    revision = stage(repo, projection, tips[target], f"docs: refresh {lane}")
    if remote_refs(repo, tuple(observed)) != observed:
        raise RuntimeError("Documentation lane inputs moved before publication")
    push_snapshots(repo, tips, {target: revision})
    return inputs[lane], revision


def _matches(
    reader: GitSource,
    revision: str | None,
    repository: str,
    lane: str,
    expected: dict[str, str | None],
) -> bool:
    if revision is None:
        return False
    manifest = json.loads(reader.read(revision, "manifest.json"))
    return (
        manifest.get("schema") == 1
        and manifest.get("kind") == "documentation-projection"
        and manifest.get("repository") == repository
        and manifest.get("lane") == lane
        and manifest.get("inputs") == expected
    )


if __name__ == "__main__":
    main()
