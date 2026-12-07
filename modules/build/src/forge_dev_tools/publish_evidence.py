"""Publish qualified evidence using Git trees, not a historical checkout."""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from forge_dev_tools.selection import select


def main() -> None:
    """Emit the immutable evidence SHA for independent downstream jobs."""
    print(publish(Path.cwd(), os.environ["GITHUB_REF_NAME"], os.environ["GITHUB_SHA"]))


def publish(repo: Path, branch: str, source: str) -> str:
    """Extend the observed build branch without rewriting any historical step."""
    repo = repo.resolve()
    if branch not in {"main", "dev"} or not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("Invalid publication source")
    names = _evidence_steps(repo, branch, source)
    source_ref = f"refs/heads/{branch}"
    target_ref = f"refs/heads/build/{branch}"
    refs = (source_ref, target_ref)
    expected = _remote_refs(repo, refs)
    if expected.get(source_ref) != source or _git(repo, "rev-parse", "HEAD") != source:
        raise RuntimeError("Publication source moved")
    parent = expected.get(target_ref)
    marker = repo / "step.txt"
    tag_ref = (
        f"refs/tags/snapshot/{names[0]}"
        if branch == "dev" and marker.is_file() and len(names) == 1
        else None
    )
    frozen = _snapshot_ref(repo, tag_ref) if tag_ref else None
    if parent:
        _git(repo, "fetch", "--depth=1", "--no-tags", "origin", target_ref)
        if _git(repo, "rev-parse", "FETCH_HEAD") != parent:
            raise RuntimeError("Publication target moved during fetch")
    if frozen:
        _verify_frozen_maintenance(repo, source, names[0], frozen, parent)
        print(
            f"Qualified maintenance; retain immutable {names[0]} evidence",
            file=sys.stderr,
        )
        return ""
    git_dir = _git(repo, "rev-parse", "--absolute-git-dir")
    build = repo / "build"
    with tempfile.TemporaryDirectory(prefix="forge-evidence-") as directory:
        env = {
            **os.environ,
            "GIT_INDEX_FILE": str(Path(directory) / "index"),
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": (
                "41898282+github-actions[bot]@users.noreply.github.com"
            ),
        }
        _git(repo, "read-tree", parent or "--empty", env=env)
        _git(
            build,
            f"--git-dir={git_dir}",
            f"--work-tree={build}",
            "add",
            "-f",
            "-A",
            "--",
            *names,
            env=env,
        )
        tree = _git(repo, "write-tree", env=env)
        unchanged = parent and tree == _git(repo, "rev-parse", f"{parent}^{{tree}}")
        if unchanged:
            commit = parent
        else:
            parents = ("-p", parent) if parent else ()
            commit = _git(
                repo,
                "commit-tree",
                tree,
                *parents,
                "-m",
                f"build: qualify {branch} at {source}",
                env=env,
            )
    if _remote_refs(repo, refs) != expected:
        raise RuntimeError("Publication source or target moved")
    if tag_ref and _snapshot_ref(repo, tag_ref) is not None:
        raise RuntimeError("Milestone archived during publication")
    if not unchanged:
        # The new commit is always a direct child of parent. The exact lease
        # only prevents a concurrent publisher from changing that parent.
        _git(
            repo,
            "push",
            f"--force-with-lease={target_ref}:{parent or ''}",
            "origin",
            f"{commit}:{target_ref}",
        )
    assert commit is not None
    return commit


def _snapshot_ref(repo: Path, ref: str) -> str | None:
    result = _git(repo, "ls-remote", "--refs", "origin", ref)
    if not result:
        return None
    sha, actual = result.split()
    if actual != ref or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid immutable snapshot reference")
    return sha


def _verify_frozen_maintenance(
    repo: Path, source: str, step: str, snapshot: str, evidence: str | None
) -> None:
    """Validate a read-only tooling delivery without replacing accepted evidence."""
    if not evidence:
        raise ValueError("Archived milestone has no published evidence")
    _git(repo, "fetch", "--depth=2", "--no-tags", "origin", snapshot)
    parents = _git(repo, "show", "-s", "--format=%P", snapshot).split()
    if len(parents) != 2:
        raise ValueError("Expected accepted milestone archive")
    accepted = parents[1]
    if _git(repo, "rev-parse", f"{snapshot}^{{tree}}") != _git(
        repo, "rev-parse", f"{accepted}^{{tree}}"
    ):
        raise ValueError("Archive source tree differs")
    manifest = json.loads(_git(repo, "show", f"{evidence}:{step}/manifest.json"))
    if (
        manifest.get("source_sha") != accepted
        or manifest.get("step") != step
        or manifest.get("branch") != "dev"
        or manifest.get("exploratory") is not False
        or manifest.get("result") != "passed"
        or manifest.get("native_scope") != "primary"
        or manifest.get("gates")
        != dict.fromkeys(("static", "unit", "integration", "docs", "backend"), "passed")
    ):
        raise ValueError("Archived evidence provenance differs")
    changed = _git(repo, "diff", "--no-renames", "--name-only", "-z", snapshot, source)
    allowed_roots = ("docs/", "site/", "tools/", "modules/")
    allowed_files = {
        "AGENTS.md",
        "README.md",
        "design-log.md",
        "model-authoring.md",
        "test-migration.md",
        "build.yml",
        ".github/workflows/ci.yml",
        ".github/workflows/build-request.yml",
        ".github/workflows/merge-policy.yml",
        ".github/merge-policy/merge.py",
        ".github/merge-policy/test_merge.py",
        ".github/workflows/module-checks.yml",
        ".github/workflows/pages.yml",
        ".github/workflows/history.yml",
        ".github/workflows/history-validation.yml",
        ".github/workflows/agent-docs.yml",
        ".github/workflows/developer-workflow-pilot.yml",
        ".github/workflows/native-reproduction-pilot.yml",
        ".github/actions/render-pages/action.yml",
        ".github/actions/software-changes/action.yml",
        ".github/actions/software-changes/classify.py",
        ".github/actions/software-changes/test_classify.py",
        ".github/actions/qualify/action.yml",
        ".github/workflows/archive.yml",
        ".github/workflows/extended-models.yml",
        ".github/workflows/maintenance.yml",
        ".github/workflows/historical-api-maintenance.yml",
        ".github/workflows/pr-output.yml",
        ".github/workflows/pr-claim-change.yml",
    }
    rejected = [
        path
        for path in changed.split("\0")
        if path and path not in allowed_files and not path.startswith(allowed_roots)
    ]
    if rejected:
        raise ValueError(
            f"Archived milestone requires a new step for changes: {rejected}"
        )


def _evidence_steps(repo: Path, branch: str, source: str) -> list[str]:
    build = repo / "build"
    summary = json.loads((build / "summary.json").read_text(encoding="utf-8"))
    if (
        summary.get("source_sha") != source
        or summary.get("mode") != "qualification"
        or summary.get("result") != "passed"
        or summary.get("scope") not in {"active-step", "all-steps"}
    ):
        raise ValueError("Invalid qualification summary")
    selection = select(
        repo, branch, False, active_step=summary["scope"] == "active-step"
    )
    names = sorted(selection.steps)
    rows = summary["steps"]
    if (
        sorted(row["step"] for row in rows) != names
        or sorted(path.name for path in build.glob("step*")) != names
    ):
        raise ValueError("Qualification evidence inventory differs from selection")
    for row in rows:
        name = row["step"]
        manifest = json.loads(
            (build / name / "manifest.json").read_text(encoding="utf-8")
        )
        if (
            manifest != row
            or manifest["branch"] != branch
            or manifest["source_sha"] != source
            or manifest["exploratory"] is not False
            or manifest["result"] != "passed"
            or manifest["gates"] != dict.fromkeys(selection.steps[name], "passed")
        ):
            raise ValueError(f"Unqualified evidence: {name}")
    return names


def _remote_refs(repo: Path, refs: tuple[str, str]) -> dict[str, str]:
    lines = _git(repo, "ls-remote", "--heads", "origin", *refs)
    return {ref: sha for sha, ref in (line.split() for line in lines.splitlines())}


def _git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, env=env, text=True).strip()


if __name__ == "__main__":
    main()
