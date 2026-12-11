"""Accept already generated documentation without loading the generator."""

import json
import re
from pathlib import Path

from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)
from forge_dev_tools.pages.inputs.lane_identity import PERMANENT_LANES as LANES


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
