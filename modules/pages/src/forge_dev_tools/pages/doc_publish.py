"""Refresh stable/development document branches from trusted source and evidence."""

import argparse
import json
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
from forge_dev_tools.pages.prepare_checkout import prepare_checkout

LANES = ("main", "dev")
INPUTS = tuple(
    f"refs/heads/{name}" for name in ("main", "dev", "build/main", "build/dev")
)
TARGETS = tuple(f"refs/heads/doc/{lane}" for lane in LANES)


def main() -> None:
    """Refresh only missing or stale stable/development document projections."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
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
