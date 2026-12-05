"""Publish the generated site as a dedicated gh-pages branch."""

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path


def main() -> None:
    """Publish the complete rendered site, without running qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, required=True)
    args = parser.parse_args()
    publish(args.repo.resolve(), args.site.resolve())


def publish(repo: Path, site: Path) -> None:
    """Publish an atomic site snapshot, rejecting moved source/evidence refs."""
    for required in ("index.html", "dev/index.html", "pr/index.html"):
        if not (site / required).is_file():
            raise ValueError(f"Missing generated page: {required}")
    refs = ("main", "dev", "build/main", "build/dev", "build/pr")
    expected = {}
    for ref in refs:
        result = subprocess.run(
            ["git", "rev-parse", "--verify", f"refs/remotes/origin/{ref}"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )
        expected[ref] = result.stdout.strip() if result.returncode == 0 else ""
    _require_fresh(repo, expected)
    target = _git(repo, "ls-remote", "--heads", "origin", "refs/heads/gh-pages")
    with tempfile.TemporaryDirectory(prefix="forge-pages-") as directory:
        work = Path(directory) / "site"
        try:
            if target:
                _git(
                    repo,
                    "fetch",
                    "--depth=1",
                    "--no-tags",
                    "origin",
                    "refs/heads/gh-pages",
                )
                _git(repo, "worktree", "add", "--detach", str(work), "FETCH_HEAD")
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
            if _git(work, "diff", "--cached", "--name-only"):
                _git(
                    work,
                    "commit",
                    "-m",
                    "pages: publish evidence lanes",
                )
                _require_fresh(repo, expected)
                _git(work, "push", "origin", "HEAD:refs/heads/gh-pages")
        finally:
            subprocess.run(
                ["git", "worktree", "remove", "--force", str(work)],
                cwd=repo,
                check=False,
                capture_output=True,
            )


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
