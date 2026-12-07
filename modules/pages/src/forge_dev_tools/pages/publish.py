"""Publish the generated site as a dedicated gh-pages branch."""

import argparse
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from time import perf_counter
from urllib.parse import quote

from forge_dev_tools.pages.doc_compose import REFS as _DOCUMENT_REFS
from forge_dev_tools.pages.git_snapshot import (
    fetch_tips,
    push_snapshots,
    remote_refs,
    stage,
)

_INPUT_REFS = ("main", "dev", "build/main", "build/dev", "build/test")
_HISTORY_ROUTES = {b"history", b"steps"}
_HISTORY_INDEX = ".forge-history-records.json"


def main() -> None:
    """Publish the complete rendered site, without running qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--expected-refs-json")
    parser.add_argument("--lane", choices=("main", "dev", "test"))
    parser.add_argument("--current-only", action="store_true")
    args = parser.parse_args()
    if args.current_only and args.lane not in {"main", "dev"}:
        parser.error("--current-only requires main or dev lane")
    if args.lane:
        if args.expected_refs_json is None:
            parser.error("--lane requires --expected-refs-json")
        publish_lane(
            args.repo,
            args.site,
            args.lane,
            json.loads(args.expected_refs_json),
            current_only=args.current_only,
        )
        return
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
                if any(
                    _history_initialized(repo, previous, lane)
                    for lane in ("main", "dev")
                ):
                    raise RuntimeError(
                        "Independent history initialized; combined publication disabled"
                    )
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


def publish_lane(
    repo: Path,
    site: Path,
    lane: str,
    expected_refs: dict[str, str],
    *,
    current_only: bool = False,
) -> bool:
    """Replace a static lane, or only its current pages after history bootstrap."""
    _validate_lane_refs(lane, expected_refs)
    repo, site = repo.resolve(), site.absolute()
    if site.is_symlink() or not (site / "index.html").is_file():
        raise ValueError("Missing lane landing page")
    for path in site.rglob("*"):
        if (
            path.is_symlink()
            or path.name.lower() == ".git"
            or not (path.is_file() or path.is_dir())
        ):
            raise ValueError(f"Unsafe generated site entry: {path}")
    if lane == "main" and any(
        path.name.lower() in {"dev", "test", "pr", ".nojekyll"}
        for path in site.iterdir()
    ):
        raise ValueError("Stable output contains a reserved route")

    if current_only:
        if lane not in {"main", "dev"}:
            raise ValueError("Current-only publication requires main or dev")
        if any(
            path.name.lower().encode() in _HISTORY_ROUTES for path in site.iterdir()
        ):
            raise ValueError("Current-only output overlaps history routes")

    target = "refs/heads/gh-pages"
    _require_fresh(repo, expected_refs)
    content = stage(repo, site, None, f"pages: stage {lane}")
    tree = _git(repo, "rev-parse", f"{content}^{{tree}}")
    alias = _test_alias_tree(repo, site) if lane == "test" else None
    original = None
    for attempt in range(3):
        _require_fresh(repo, expected_refs)
        observed = remote_refs(repo, (target,))
        parent = observed[target]
        try:
            fetch_tips(repo, observed)
        except RuntimeError:
            if remote_refs(repo, (target,)) != observed:
                continue
            raise
        previous = _tree_entries(repo, parent)
        if (
            not current_only
            and lane != "test"
            and _history_initialized(repo, parent, lane)
        ):
            raise RuntimeError(
                "Independent history initialized; full-lane publication disabled"
            )
        own = _owned_entries(previous, lane)
        history: dict[bytes, bytes] = {}
        if current_only:
            own, history = _split_history(repo, parent, previous, lane)
        if original is None:
            original = own
        elif own != original:
            raise RuntimeError("The same Pages lane moved during publication")

        lane_tree = tree
        if lane == "main" and parent:
            lane_tree = _retain_legacy_assets(repo, parent, tree, previous)
        if current_only:
            lane_tree = _write_tree(repo, {**_tree_entries(repo, lane_tree), **history})
        entries = _replace_lane_entries(repo, previous, lane_tree, lane, alias=alias)
        combined = _write_tree(repo, entries)
        if parent and combined == _git(repo, "rev-parse", f"{parent}^{{tree}}"):
            _require_fresh(repo, expected_refs)
            if remote_refs(repo, (target,)) == observed:
                return False
            continue
        env = {
            **os.environ,
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": (
                "41898282+github-actions[bot]@users.noreply.github.com"
            ),
        }
        parents = ["-p", parent] if parent else []
        commit = subprocess.check_output(
            ["git", "commit-tree", combined, *parents, "-m", f"pages: publish {lane}"],
            cwd=repo,
            env=env,
            text=True,
        ).strip()
        _require_fresh(repo, expected_refs)
        try:
            return push_snapshots(repo, observed, {target: commit})
        except (RuntimeError, subprocess.CalledProcessError):
            if remote_refs(repo, (target,)) == observed:
                raise
            if attempt == 2:
                break
    raise RuntimeError("Pages target moved repeatedly; retry this lane")


def _validate_lane_refs(lane: str, expected: dict[str, str]) -> None:
    if lane not in {"main", "dev", "test"}:
        raise ValueError("Unknown publication lane")
    required = {f"build/{lane}", f"doc/{lane}"}
    if lane != "test":
        required.add(lane)
    allowed = [required]
    if lane == "test":
        allowed.extend(required | {base} for base in ("main", "dev"))
    if set(expected) not in allowed:
        raise ValueError("Invalid lane input refs")
    for name, sha in expected.items():
        if not isinstance(sha, str) or (
            not re.fullmatch(r"[a-f0-9]{40}", sha)
            and not (sha == "" and name == f"build/{lane}" and lane != "test")
        ):
            raise ValueError(f"Invalid lane input identity: {name}")


def _tree_entries(
    repo: Path, revision: str | None, *, recursive: bool = False
) -> dict[bytes, bytes]:
    if revision is None:
        return {}
    flags = ["-r"] if recursive else []
    raw = subprocess.check_output(["git", "ls-tree", "-z", *flags, revision], cwd=repo)
    return {
        entry.split(b"\t", 1)[1]: entry + b"\0" for entry in raw.split(b"\0") if entry
    }


def _write_tree(repo: Path, entries: dict[bytes, bytes]) -> str:
    """Compose existing Git tree entries without reading historic blobs."""
    return (
        subprocess.check_output(
            ["git", "mktree", "-z", "--missing"],
            cwd=repo,
            input=b"".join(entries.values()),
        )
        .decode()
        .strip()
    )


def _history_initialized(repo: Path, parent: str | None, lane: str) -> bool:
    """Reject obsolete full publication once a history index has been installed."""
    if parent is None:
        return False
    prefix = "dev/" if lane == "dev" else ""
    route = f"{prefix}history/{_HISTORY_INDEX}"
    return bool(_git(repo, "ls-tree", parent, "--", route))


def _split_history(
    repo: Path,
    parent: str | None,
    previous: dict[bytes, bytes],
    lane: str,
) -> tuple[dict[bytes, bytes], dict[bytes, bytes]]:
    """Partition current and historical ownership inside an existing lane."""
    owned = _owned_entries(previous, lane)
    if lane == "dev" and parent and b"dev" in owned:
        owned = _tree_entries(repo, f"{parent}:dev")
    history = {name: owned[name] for name in _HISTORY_ROUTES if name in owned}
    if set(history) != _HISTORY_ROUTES or any(
        not entry.startswith(b"040000 tree ") for entry in history.values()
    ):
        raise RuntimeError("History bootstrap required before current-only publication")
    current = {name: entry for name, entry in owned.items() if name not in history}
    return current, history


def _owned_entries(entries: dict[bytes, bytes], lane: str) -> dict[bytes, bytes]:
    if lane == "main":
        return {
            name: entry
            for name, entry in entries.items()
            if name not in {b"dev", b"test", b"pr", b".nojekyll"}
        }
    names = {b"test", b"pr"} if lane == "test" else {lane.encode()}
    return {name: entries[name] for name in names if name in entries}


def _replace_lane_entries(
    repo: Path,
    previous: dict[bytes, bytes],
    tree: str,
    lane: str,
    *,
    alias: str | None = None,
) -> dict[bytes, bytes]:
    owned = _owned_entries(previous, lane)
    entries = {name: entry for name, entry in previous.items() if name not in owned}
    if lane == "main":
        entries.update(_tree_entries(repo, tree))
    else:
        name = lane.encode()
        entries[name] = b"040000 tree " + tree.encode() + b"\t" + name + b"\0"
    if alias is not None:
        entries[b"pr"] = b"040000 tree " + alias.encode() + b"\tpr\0"
    if b".nojekyll" not in entries:
        blob = subprocess.check_output(
            ["git", "hash-object", "-w", "--stdin"], cwd=repo, input=b""
        ).strip()
        entries[b".nojekyll"] = b"100644 blob " + blob + b"\t.nojekyll\0"
    return entries


def _retain_legacy_assets(
    repo: Path, parent: str, tree: str, previous: dict[bytes, bytes]
) -> str:
    """Keep immutable shared assets until the old combined-site lanes migrate."""
    legacy_dev = b"dev" in previous and not _git(repo, "ls-tree", parent, "dev/css")
    legacy_test = b"pr" in previous and b"test" not in previous
    if not (legacy_dev or legacy_test):
        return tree
    current = _tree_entries(repo, tree, recursive=True)
    retained = [
        entry
        for path, entry in _tree_entries(repo, parent, recursive=True).items()
        if path not in current
        and (b"/" not in path or path.startswith((b"css/", b"js/")))
        and re.search(rb"\.[0-9a-f]{64}\.(?:css|js|json)$", path)
    ]
    if not retained:
        return tree
    with tempfile.TemporaryDirectory(prefix="forge-legacy-assets-") as directory:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(directory) / "index")}
        subprocess.check_call(["git", "read-tree", tree], cwd=repo, env=env)
        subprocess.run(
            ["git", "update-index", "-z", "--index-info"],
            cwd=repo,
            env=env,
            input=b"".join(retained),
            check=True,
        )
        return subprocess.check_output(
            ["git", "write-tree", "--missing-ok"], cwd=repo, env=env, text=True
        ).strip()


def _test_alias_tree(repo: Path, site: Path) -> str:
    """Preserve old PR HTML links as redirects, not a second output lane."""
    with tempfile.TemporaryDirectory(prefix="forge-test-alias-") as directory:
        root = Path(directory)
        for page in site.rglob("*.html"):
            relative = page.relative_to(site)
            target = Path("test") / relative
            if page.name == "index.html":
                target = target.parent
            url = quote(
                posixpath.relpath(
                    target.as_posix(), (Path("pr") / relative.parent).as_posix()
                ),
                safe="/",
            )
            if page.name == "index.html":
                url += "/"
            escaped = html.escape(url, quote=True)
            out = root / relative
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(
                '<!doctype html><html lang="en"><meta charset="utf-8">'
                f'<link rel="canonical" href="{escaped}">'
                f"<script>location.replace(new URL({json.dumps(url)}, location.href).href"
                " + location.search + location.hash);</script>"
                f'<meta http-equiv="refresh" content="0; url={escaped}">'
                f'<title>Moved to test</title><a href="{escaped}">Open test output</a>\n',
                encoding="utf-8",
            )
        commit = stage(repo, root, None, "pages: stage legacy test redirects")
        return _git(repo, "rev-parse", f"{commit}^{{tree}}")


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
