"""Stage complete data-only Git snapshots without checking out old blobs."""

import os
import re
import subprocess
import tempfile
from pathlib import Path


def remote_refs(repo: Path, targets: tuple[str, ...]) -> dict[str, str | None]:
    """Read the exact requested remote refs, including absence."""
    result: dict[str, str | None] = dict.fromkeys(targets)
    for line in _git(
        repo, "ls-remote", "--refs", "origin", *targets
    ).splitlines():
        sha, ref = line.split()
        if ref not in result or not re.fullmatch(r"[a-f0-9]{40}", sha):
            raise ValueError("Unexpected snapshot output ref.")
        result[ref] = sha
    return result


def stage(repo: Path, output: Path, parent: str | None, message: str) -> str:
    """Write a complete independent tree without changing the checkout."""
    if not output.is_dir() or output.is_symlink():
        raise ValueError("Missing snapshot output directory.")
    for path in output.rglob("*"):
        if (
            path.is_symlink()
            or path.name.lower() == ".git"
            or not (path.is_dir() or path.is_file())
        ):
            raise ValueError(f"Unsafe snapshot output entry: {path}")
    git_dir = _git(repo, "rev-parse", "--absolute-git-dir")
    with tempfile.TemporaryDirectory(prefix="forge-snapshot-index-") as directory:
        env = {
            **os.environ,
            "GIT_INDEX_FILE": str(Path(directory) / "index"),
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": (
                "41898282+github-actions[bot]@users.noreply.github.com"
            ),
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": (
                "41898282+github-actions[bot]@users.noreply.github.com"
            ),
        }

        def git(*args: str) -> str:
            return subprocess.check_output(
                [
                    "git",
                    f"--git-dir={git_dir}",
                    f"--work-tree={output.resolve()}",
                    *args,
                ],
                cwd=output,
                env=env,
                text=True,
            ).strip()

        git("read-tree", "--empty")
        git("add", "-f", "-A", "--", ".")
        tree = git("write-tree")
        if parent and tree == git("rev-parse", f"{parent}^{{tree}}"):
            return parent
        parents = ("-p", parent) if parent else ()
        return git("commit-tree", tree, *parents, "-m", message)


def fetch_tips(repo: Path, expected: dict[str, str | None]) -> None:
    """Fetch only previous commit/tree metadata, once per distinct tip."""
    fetched: set[str] = set()
    for ref, sha in expected.items():
        if sha is not None and sha not in fetched:
            _git(
                repo,
                "fetch",
                "--depth=1",
                "--no-tags",
                "--filter=blob:none",
                "origin",
                ref,
            )
            if _git(repo, "rev-parse", "FETCH_HEAD") != sha:
                raise RuntimeError("Snapshot output tip moved during fetch.")
            fetched.add(sha)


def push_snapshots(
    repo: Path, expected: dict[str, str | None], commits: dict[str, str]
) -> bool:
    """Atomically advance exactly the staged refs with exact leases."""
    if set(expected) != set(commits):
        raise ValueError("Incomplete snapshot output set")
    if remote_refs(repo, tuple(expected)) != expected:
        raise RuntimeError("Snapshot output target moved before publication.")
    if all(expected[ref] == sha for ref, sha in commits.items()):
        return False
    _git(
        repo,
        "push",
        "--atomic",
        "--no-thin",
        *(f"--force-with-lease={ref}:{expected[ref] or ''}" for ref in expected),
        "origin",
        *(f"{commits[ref]}:{ref}" for ref in expected),
    )
    return True


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
