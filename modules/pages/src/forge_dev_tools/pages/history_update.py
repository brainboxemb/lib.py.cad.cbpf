"""Run history maintenance independently from current Pages publication."""

import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from forge_dev_tools.archive import (
    INVESTIGATIONS,
    PARKED_STEPS,
    validate_investigation,
)
from forge_dev_tools.pages.git_snapshot import fetch_tips, push_snapshots, remote_refs
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_bootstrap import bootstrap_index
from forge_dev_tools.pages.history_projection import (
    prefetch_step_evidence,
    project_accepted_step,
    project_investigation_step,
    validate_accepted_step,
)
from forge_dev_tools.pages.history_publish import (
    history_identity,
    publish_append,
    publish_stable_fill,
    read_history_records,
)
from forge_dev_tools.pages.history_render import render_append, render_stable_fill
from forge_dev_tools.pages.site_build import _tree_digest

_TARGET = "refs/heads/gh-pages"
_STEP = re.compile(r"step[0-9]{4}")
_SHA = re.compile(r"[0-9a-f]{40}")


def main() -> None:
    """Prepare or publish a single history update using trusted renderer code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "publish", "bootstrap"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--lane", choices=("main", "dev"), required=True)
    parser.add_argument("--step")
    parser.add_argument("--repository", required=True)
    parser.add_argument("--bundle", type=Path)
    args = parser.parse_args()
    repo = args.root.resolve()
    if args.mode == "bootstrap":
        if args.step or args.bundle:
            parser.error("Bootstrap does not take a step or bundle")
        print(f"History index changed: {publish_bootstrap(repo, args.lane)}")
        return
    if args.step is None or args.bundle is None:
        parser.error("Prepare and publish require a step and bundle")
    bundle = args.bundle.resolve()
    if args.mode == "prepare":
        if args.lane == "main":
            prepare_stable_history(repo, args.repository, args.step, bundle)
        else:
            prepare_update(repo, args.repository, args.lane, args.step, bundle)
    else:
        changed = (
            publish_stable_history(repo, args.step, bundle)
            if args.lane == "main"
            else publish_update(repo, args.lane, args.step, bundle)
        )
        print("History changed:", changed)


def resolve_accepted(repo: Path, step: str) -> tuple[str, str, str]:
    """Fetch one immutable tag and its exact source/evidence, never all tags."""
    if not _STEP.fullmatch(step) or step in INVESTIGATIONS:
        raise ValueError("Invalid history step")
    tag = f"refs/tags/snapshot/{step}"
    snapshot = remote_refs(repo, (tag,))[tag]
    if snapshot is None:
        raise ValueError("Accepted snapshot tag is missing")
    _git(
        repo, "fetch", "--depth=1", "--no-tags", "--no-filter", "origin", f"{tag}:{tag}"
    )
    reader = GitSource(repo)
    if reader.revision(tag) != snapshot:
        raise RuntimeError("Accepted snapshot tag moved")
    message = _git(repo, "show", "-s", "--format=%B", snapshot)
    match = re.fullmatch(
        rf"Archive {step}\n\nAccepted source ([0-9a-f]{{40}})\n"
        r"Evidence ([0-9a-f]{40})",
        message,
    )
    if match is None:
        raise ValueError("Snapshot does not bind accepted source and evidence")
    source, evidence = match.groups()
    if reader.revision(source) != source:
        _git(repo, "fetch", "--depth=1", "--no-tags", "--no-filter", "origin", source)
    if reader.revision(evidence) != evidence:
        # The evidence commit contains all previous steps. Fetch tree metadata
        # first; the producer subsequently batches only selected-step text.
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            evidence,
        )
    if any(reader.revision(sha) != sha for sha in (source, evidence)):
        raise ValueError("Accepted source or evidence is unavailable")
    validate_accepted_step(reader, repo, step, snapshot, source, evidence)
    return snapshot, source, evidence


def resolve_archived(repo: Path, step: str, lane: str) -> tuple[str, str, str]:
    """Resolve an investigation only for development history, not qualification."""
    if step not in INVESTIGATIONS:
        return resolve_accepted(repo, step)
    if lane != "dev":
        raise ValueError("Investigation is not a qualified stable milestone")
    tag = f"refs/tags/snapshot/{step}"
    snapshot = remote_refs(repo, (tag,))[tag]
    if snapshot is None:
        raise ValueError("Investigation snapshot tag is missing")
    # Keep the closure and evidence parents, including the original tested heads.
    _git(
        repo, "fetch", "--depth=4", "--no-tags", "--no-filter", "origin", f"{tag}:{tag}"
    )
    if GitSource(repo).revision(tag) != snapshot:
        raise RuntimeError("Investigation snapshot tag moved")
    evidence = validate_investigation(repo, step, snapshot)
    return snapshot, INVESTIGATIONS[step].source, evidence


def stable_visibility(repo: Path, step: str) -> dict[str, str]:
    """Require a primary stable qualification before exposing a step on main."""
    names = ("refs/heads/main", "refs/heads/build/main")
    refs = remote_refs(repo, names)
    fetch_tips(repo, refs)
    source, evidence = (refs[name] for name in names)
    if source is None or evidence is None:
        raise ValueError("Stable qualification unavailable")
    reader = GitSource(repo)
    if reader.active_step(source) != step:
        raise ValueError("Step is not the current stable milestone")
    root = f"current/{step}" if reader.tree(evidence, f"current/{step}") else step
    manifest = json.loads(reader.read(evidence, f"{root}/manifest.json"))
    gates = {"static", "unit", "integration", "docs", "backend"}
    if (
        manifest.get("step") != step
        or manifest.get("branch") != "main"
        or manifest.get("source_sha") != source
        or manifest.get("result") != "passed"
        or manifest.get("exploratory") is not False
        or manifest.get("native_scope") != "primary"
        or set(manifest.get("gates", {})) != gates
        or set(manifest["gates"].values()) != {"passed"}
    ):
        raise ValueError("Stable step is not fully qualified at the exact source")
    if remote_refs(repo, names) != refs:
        raise RuntimeError("Stable visibility inputs moved")
    return {"source": source, "evidence": evidence}


def _published(repo: Path, lane: str) -> tuple[str, tuple[str, str], dict[str, Any]]:
    refs = remote_refs(repo, (_TARGET,))
    parent = refs[_TARGET]
    if parent is None:
        raise RuntimeError("History bootstrap required")
    fetch_tips(repo, refs)
    lease = history_identity(repo, parent, lane)
    records = read_history_records(repo, parent, lane)
    return parent, lease, records


def prepare_update(
    repo: Path, repository: str, lane: str, step: str, bundle: Path
) -> None:
    """Render a read-only bundle, containing exactly one new step."""
    if bundle.exists() or bundle.is_symlink():
        raise ValueError("History bundle destination exists")
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    snapshot, source, evidence = resolve_archived(repo, step, lane)
    visibility = stable_visibility(repo, step) if lane == "main" else None
    _, lease, records = _published(repo, lane)
    bundle.mkdir(parents=True)
    # Bootstrap records describe already-published HTML, not newly generated data.
    old = records.get(step)
    record: dict[str, str] | None = None
    if old is not None:
        if old.get("legacy") is not True and any(
            old.get(key) != value
            for key, value in (
                ("snapshot", snapshot),
                ("source", source),
                ("evidence", evidence),
            )
        ):
            raise ValueError("Existing history identity differs")
    else:
        projection = bundle / "projection"
        if step in INVESTIGATIONS:
            record = project_investigation_step(
                repo, repository, step, snapshot, source, evidence, projection
            )
        else:
            prefetch_step_evidence(repo, evidence, step)
            record = project_accepted_step(
                repo, repository, step, snapshot, source, evidence, projection
            )
        build = bundle / "build"
        render_append(repo / "site", projection, build, lane, records, record)
        shutil.move(str(build / "public"), str(bundle / "public"))
        shutil.rmtree(projection)
        shutil.rmtree(build)
    metadata = {
        "schema": 1,
        "lane": lane,
        "step": step,
        "snapshot": snapshot,
        "source": source,
        "evidence": evidence,
        "visibility": visibility,
        "lease": list(lease),
        "record": record,
        "digest": _tree_digest(bundle / "public") if record else None,
    }
    (bundle / "manifest.json").write_text(
        json.dumps(metadata, sort_keys=True) + "\n", encoding="utf-8"
    )


def publish_update(repo: Path, lane: str, step: str, bundle: Path) -> bool:
    """Validate a read-only render bundle and publish only its history scope."""
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid history lane")
    if bundle.is_symlink() or any(
        path.is_symlink() or path.name.lower() == ".git" for path in bundle.rglob("*")
    ):
        raise ValueError("Unsafe history bundle")
    metadata = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    snapshot, source, evidence = resolve_archived(repo, step, lane)
    visibility = stable_visibility(repo, step) if lane == "main" else None
    if (
        metadata.get("schema") != 1
        or metadata.get("lane") != lane
        or metadata.get("step") != step
        or metadata.get("snapshot") != snapshot
        or metadata.get("source") != source
        or metadata.get("evidence") != evidence
        or metadata.get("visibility") != visibility
    ):
        raise ValueError("History bundle input identities differ")
    record = metadata.get("record")
    if record is None:
        _, _, records = _published(repo, lane)
        old = records.get(step)
        if old is None or (
            old.get("legacy") is not True
            and any(
                old.get(key) != metadata[key]
                for key in ("snapshot", "source", "evidence")
            )
        ):
            raise ValueError("History no-op does not match published record")
        if {path.name for path in bundle.iterdir()} != {"manifest.json"}:
            raise ValueError("Unexpected history no-op payload")
        return False
    if (
        not isinstance(record, dict)
        or any(
            record.get(key) != metadata[key]
            for key in ("step", "snapshot", "source", "evidence")
        )
        or {path.name for path in bundle.iterdir()} != {"manifest.json", "public"}
        or metadata.get("digest") != _tree_digest(bundle / "public")
    ):
        raise ValueError("History bundle output identities differ")
    lease = metadata.get("lease")
    if (
        not isinstance(lease, list)
        or len(lease) != 2
        or not all(isinstance(sha, str) and _SHA.fullmatch(sha) for sha in lease)
    ):
        raise ValueError("Invalid history bundle lease")
    return publish_append(repo, bundle / "public", lane, record, (lease[0], lease[1]))


def missing_stable_steps(step: str, records: dict) -> list[str]:
    """Derive the entire expected inventory from the qualified stable boundary."""
    if not _STEP.fullmatch(step) or step in INVESTIGATIONS or step in PARKED_STEPS:
        raise ValueError("Invalid qualified stable boundary")
    expected = {
        f"step{number:04d}" for number in range(int(step[4:]) + 1)
    } - PARKED_STEPS
    if set(records) - expected:
        raise ValueError("Published history exceeds the qualified stable boundary")
    return sorted(expected - set(records))


def prepare_stable_history(
    repo: Path, repository: str, step: str, bundle: Path
) -> None:
    """Project and render all missing Stable pages in one read-only bundle."""
    if bundle.exists() or bundle.is_symlink():
        raise ValueError("History bundle destination exists")
    visibility = stable_visibility(repo, step)
    _, lease, records = _published(repo, "main")
    missing = missing_stable_steps(step, records)
    bundle.mkdir(parents=True)
    additions = []
    projection = bundle / "projection"
    for name in missing:
        # Investigations use their original DEV closure, never stable qualification.
        snapshot, source, evidence = resolve_archived(repo, name, "dev")
        selected = bundle / name
        if name in INVESTIGATIONS:
            record = project_investigation_step(
                repo, repository, name, snapshot, source, evidence, selected
            )
        else:
            prefetch_step_evidence(repo, evidence, name)
            record = project_accepted_step(
                repo, repository, name, snapshot, source, evidence, selected
            )
        (projection / "content").mkdir(parents=True, exist_ok=True)
        shutil.move(
            str(selected / "content" / name), str(projection / "content" / name)
        )
        shutil.rmtree(selected)
        additions.append(record)
        print(f"Prepared stable history {name}", flush=True)
    if additions:
        build = bundle / "build"
        render_stable_fill(repo / "site", projection, build, records, additions)
        shutil.move(str(build / "public"), str(bundle / "public"))
        shutil.rmtree(projection)
        shutil.rmtree(build)
    metadata = {
        "schema": 1,
        "lane": "main",
        "step": step,
        "visibility": visibility,
        "lease": list(lease),
        "records": additions,
        "digest": _tree_digest(bundle / "public") if additions else None,
    }
    (bundle / "manifest.json").write_text(
        json.dumps(metadata, sort_keys=True) + "\n", encoding="utf-8"
    )


def publish_stable_history(repo: Path, step: str, bundle: Path) -> bool:
    """Validate the entire missing inventory and publish only history trees."""
    if bundle.is_symlink() or any(
        path.is_symlink() or path.name.lower() == ".git" for path in bundle.rglob("*")
    ):
        raise ValueError("Unsafe history bundle")
    metadata = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    visibility = stable_visibility(repo, step)
    _, lease, records = _published(repo, "main")
    missing = missing_stable_steps(step, records)
    additions = metadata.get("records")
    if (
        metadata.get("schema") != 1
        or metadata.get("lane") != "main"
        or metadata.get("step") != step
        or metadata.get("visibility") != visibility
        or metadata.get("lease") != list(lease)
        or not isinstance(additions, list)
        or [record["step"] for record in additions] != missing
    ):
        raise ValueError("Stable history bundle inventory or identities differ")
    if not additions:
        if {path.name for path in bundle.iterdir()} != {"manifest.json"}:
            raise ValueError("Unexpected history no-op payload")
        return False
    if {path.name for path in bundle.iterdir()} != {
        "manifest.json",
        "public",
    } or metadata.get("digest") != _tree_digest(bundle / "public"):
        raise ValueError("History bundle output identities differ")
    for record in additions:
        identity = resolve_archived(repo, record["step"], "dev")
        if tuple(record[key] for key in ("snapshot", "source", "evidence")) != identity:
            raise ValueError("Stable history archive identity differs")
    if stable_visibility(repo, step) != visibility:
        raise ValueError("Stable visibility inputs moved")
    return publish_stable_fill(repo, bundle / "public", additions, lease)


def publish_bootstrap(repo: Path, lane: str) -> bool:
    """Publish only the one-time index, retaining all existing HTML Git trees."""
    for _ in range(3):
        observed = remote_refs(repo, (_TARGET,))
        parent = observed[_TARGET]
        if parent is None:
            raise RuntimeError("Existing historical publication required")
        fetch_tips(repo, observed)
        tree = bootstrap_index(repo, parent, lane)
        if tree == _git(repo, "rev-parse", f"{parent}^{{tree}}"):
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
                tree,
                "-p",
                parent,
                "-m",
                f"pages: index {lane} history",
            ],
            cwd=repo,
            env=env,
            text=True,
        ).strip()
        try:
            return push_snapshots(repo, observed, {_TARGET: commit})
        except (RuntimeError, subprocess.CalledProcessError):
            if remote_refs(repo, (_TARGET,)) == observed:
                raise
    raise RuntimeError("History bootstrap target moved repeatedly")


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
