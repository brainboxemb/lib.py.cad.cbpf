"""Publish the generated site as a dedicated gh-pages branch."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from time import perf_counter

from forge_dev_tools.pages.doc_compose import REFS as _DOCUMENT_REFS

_INPUT_REFS = ("main", "dev", "build/main", "build/dev", "build/test")


def main() -> None:
    """Publish the complete rendered site, without running qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--expected-refs-json")
    args = parser.parse_args()
    expected = None
    if args.expected_refs_json is not None:
        expected = json.loads(args.expected_refs_json)
        _validate_refs(expected)
    publish(args.repo.resolve(), args.site.resolve(), expected)


def publish(
    repo: Path, site: Path, expected_refs: dict[str, str] | None = None
) -> None:
    """Publish an atomic site snapshot, rejecting moved source/evidence refs."""
    for required in ("index.html", "dev/index.html", "pr/index.html"):
        if not (site / required).is_file():
            raise ValueError(f"Missing generated page: {required}")
    for entry in site.rglob("*"):
        if (
            entry.is_symlink()
            or entry.name.lower() == ".git"
            or not (entry.is_file() or entry.is_dir())
        ):
            raise ValueError(f"Unsafe generated site entry: {entry}")
    expected = _local_refs(repo) if expected_refs is None else expected_refs
    _validate_refs(expected)
    _require_fresh(repo, expected)
    target = _git(repo, "ls-remote", "--heads", "origin", "refs/heads/gh-pages")
    with tempfile.TemporaryDirectory(prefix="forge-pages-") as directory:
        work = Path(directory) / "site"
        try:
            if target:
                started = perf_counter()
                previous = target.split()[0]
                _git(
                    repo,
                    "fetch",
                    "--depth=1",
                    "--no-tags",
                    "--filter=blob:none",
                    "origin",
                    "refs/heads/gh-pages",
                )
                if _git(repo, "rev-parse", "FETCH_HEAD") != previous:
                    raise RuntimeError("Published Pages tip moved during fetch")
                print(
                    f"Pages publication tip fetched in {perf_counter() - started:.3f}s",
                    flush=True,
                )
                _require_fresh(repo, expected)
                _git(
                    repo,
                    "worktree",
                    "add",
                    "--no-checkout",
                    "--detach",
                    str(work),
                    previous,
                )
                _git(work, "read-tree", "--empty")
            else:
                _git(repo, "worktree", "add", "--detach", str(work), "HEAD")
                _git(work, "switch", "--orphan", "gh-pages-bootstrap")
            for child in work.iterdir():
                if child.name == ".git":
                    continue
                if child.is_dir():
                    shutil.rmtree(child)
                else:
                    child.unlink()
            shutil.copytree(site, work, dirs_exist_ok=True)
            (work / ".nojekyll").touch()
            _git(work, "config", "user.name", "github-actions[bot]")
            _git(
                work,
                "config",
                "user.email",
                "41898282+github-actions[bot]@users.noreply.github.com",
            )
            _git(work, "add", "-A")
            if _git(work, "diff", "--cached", "--no-renames", "--name-only"):
                _git(
                    work,
                    "-c",
                    "diff.renames=false",
                    "commit",
                    "-q",
                    "-m",
                    "pages: publish evidence lanes",
                )
                _require_fresh(repo, expected)
                _git(work, "push", "--no-thin", "origin", "HEAD:refs/heads/gh-pages")
        finally:
            subprocess.run(
                ["git", "worktree", "remove", "--force", str(work)],
                cwd=repo,
                check=False,
                capture_output=True,
            )


def _local_refs(repo: Path) -> dict[str, str]:
    expected = {}
    for ref in _INPUT_REFS:
        result = subprocess.run(
            ["git", "rev-parse", "--verify", f"refs/remotes/origin/{ref}"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )
        expected[ref] = result.stdout.strip() if result.returncode == 0 else ""
    return expected


def _validate_refs(expected: dict[str, str]) -> None:
    if not isinstance(expected, dict) or set(expected) not in (
        set(_INPUT_REFS),
        set(_DOCUMENT_REFS),
    ):
        raise ValueError("Invalid Pages input refs: expected a complete input set")
    required = {"main", "dev"}
    if set(expected) == set(_DOCUMENT_REFS):
        required.update(("build/test", "doc/main", "doc/dev", "doc/test"))
    for ref, sha in expected.items():
        if not isinstance(sha, str) or (
            not re.fullmatch(r"[0-9a-f]{40}", sha)
            and not (sha == "" and ref not in required)
        ):
            raise ValueError(f"Invalid Pages input identity: {ref}")


def _require_fresh(repo: Path, expected: dict[str, str]) -> None:
    output = _git(
        repo, "ls-remote", "--heads", "origin", *(f"refs/heads/{r}" for r in expected)
    )
    actual = {}
    for line in output.splitlines():
        sha, ref = line.split()
        actual[ref.removeprefix("refs/heads/")] = sha
    moved = [
        f"{ref}: {sha or 'absent'} -> {actual.get(ref) or 'absent'}"
        for ref, sha in expected.items()
        if actual.get(ref, "") != sha
    ]
    if moved:
        raise RuntimeError(
            "Source or evidence moved during Pages generation; rerun Pages. "
            + "; ".join(moved)
        )


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
