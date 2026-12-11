"""Fetch only the immutable source and evidence needed by Pages."""

import argparse
import json
import re
import subprocess
import time
from pathlib import Path

from forge_dev_tools.archive import archive_index_path
from forge_dev_tools.evidence import adopted_qualification
from forge_dev_tools.pages.evidence_fetch import prefetch_evidence_text
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.lane_identity import SOURCE_REFS

_SHA = re.compile(r"[0-9a-f]{40}")
_MANIFEST = re.compile(r"(?:current/)?step[0-9]{4}/manifest\.json")


def main() -> None:
    """Prepare a shallow renderer checkout without changing its HEAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--lane", choices=("main", "dev"))
    parser.add_argument("--current-only", action="store_true")
    args = parser.parse_args()
    prepare_checkout(
        args.repo.resolve(), lane=args.lane, current_only=args.current_only
    )


def prepare_checkout(
    repo: Path,
    *,
    stable_only: bool = False,
    lane: str | None = None,
    current_only: bool = False,
) -> None:
    """Fetch current lane inputs and exact selected qualification sources.

    The current_only option remains accepted for existing callers.
    """
    started = time.monotonic()
    head = _git(repo, "rev-parse", "HEAD")
    refs = _advertised_refs(repo, stable_only=stable_only, lane=lane)
    destinations = {
        ref: ref.replace("refs/heads/", "refs/remotes/origin/", 1)
        if ref.startswith("refs/heads/")
        else ref
        for ref in refs
    }
    # Fetch build metadata, not the complete historical evidence corpus.
    builds = {"refs/heads/build/main", "refs/heads/build/dev"}
    _fetch(
        repo,
        [f"+{ref}:{destinations[ref]}" for ref in sorted(refs.keys() - builds)],
    )
    _fetch(
        repo,
        [f"+{ref}:{destinations[ref]}" for ref in sorted(refs.keys() & builds)],
        partial=True,
    )
    for ref, sha in refs.items():
        if _git(repo, "rev-parse", destinations[ref]) != sha:
            raise RuntimeError(f"Pages input moved during fetch: {ref}")
    print(f"Pages exact refs: {len(refs)} in {time.monotonic() - started:.1f}s")

    reader = GitSource(repo)
    lanes = (lane,) if lane else ("main", "dev")
    required = _current_sources(reader, repo, lanes)
    missing = sorted(sha for sha in required if reader.revision(sha) is None)
    _fetch(repo, missing)
    unresolved = [sha for sha in missing if reader.revision(sha) != sha]
    if unresolved:
        raise RuntimeError(f"Required Pages source commits unavailable: {unresolved}")
    if not stable_only and lane is None:
        _optional_candidate(reader, repo)
    if _git(repo, "rev-parse", "HEAD") != head:
        raise RuntimeError("Pages input fetch changed the renderer checkout")
    print(
        f"Pages exact sources: {len(required)} required, {len(missing)} fetched; "
        f"input fetch total {time.monotonic() - started:.1f}s"
    )


def _advertised_refs(
    repo: Path,
    *,
    stable_only: bool = False,
    lane: str | None = None,
) -> dict[str, str]:
    if lane not in (None, "main", "dev"):
        raise ValueError("Invalid source publication lane")
    branches = (
        (lane, f"build/{lane}")
        if lane
        else SOURCE_REFS[:4]
        if stable_only
        else SOURCE_REFS
    )
    patterns = [f"refs/heads/{name}" for name in branches]
    output = _git(repo, "ls-remote", "--refs", "origin", *patterns)
    refs = {}
    for line in output.splitlines():
        sha, ref = line.split()
        if not _SHA.fullmatch(sha):
            raise ValueError(f"Invalid advertised object ID: {sha}")
        if ref not in patterns:
            continue
        refs[ref] = sha
    for name in (lane,) if lane else ("main", "dev"):
        if f"refs/heads/{name}" not in refs:
            raise RuntimeError(f"Missing Pages source branch: {name}")
    return refs


def _current_sources(reader: GitSource, repo: Path, lanes: tuple[str, ...]) -> set[str]:
    """Resolve the latest passing evidence and its comparison source only."""
    required: set[str] = set()
    for lane in lanes:
        source = reader.revision(f"refs/remotes/origin/{lane}")
        evidence = reader.revision(f"refs/remotes/origin/build/{lane}")
        if source is None or evidence is None:
            continue
        if lane == "dev":
            prefetch_evidence_text(repo, evidence, "agent", required=False)
        active = reader.active_step(source)
        evidence_files = set(reader.files(evidence))
        manifests = sorted(
            (path for path in evidence_files if _MANIFEST.fullmatch(path)),
            key=lambda path: (path == f"current/{active}/manifest.json", path),
            reverse=True,
        )
        manifests = [
            path
            for path in manifests
            if not path.startswith("current/")
            or path == f"current/{active}/manifest.json"
        ]
        for path in manifests:
            manifest = json.loads(reader.read(evidence, path))
            gates = manifest.get("gates", {})
            status = manifest.get("result") or (
                "passed"
                if gates and all(value == "passed" for value in gates.values())
                else "unavailable"
            )
            if status != "passed":
                continue
            root = path.removesuffix("/manifest.json")
            step = root.split("/")[-1]
            prefetch_evidence_text(repo, evidence, root)
            sha = _qualified_source(reader, evidence, evidence_files, path, manifest)
            if isinstance(sha, str) and _SHA.fullmatch(sha):
                required.add(sha)
            files = set(reader.files(source))
            active = reader.active_step(source)
            if active is None:
                break
            if step >= active or reader.tree(source, step):
                break
            index = archive_index_path(files)
            row = (
                json.loads(reader.read(source, index))["steps"].get(step)
                if index is not None
                else None
            )
            if row:
                required.add(_source_sha(row["commit"]))
            else:
                # Legacy archives can lack an index row. Resolve only this tag.
                tag = f"refs/tags/snapshot/{step}"
                advertised = _git(repo, "ls-remote", "--refs", "origin", tag)
                if advertised:
                    sha, name = advertised.split()
                    if name != tag or not _SHA.fullmatch(sha):
                        raise ValueError(f"Invalid current snapshot ref: {tag}")
                    _fetch(repo, [f"+{tag}:{tag}"])
                    if _git(repo, "rev-parse", tag) != sha:
                        raise RuntimeError(f"Current snapshot ref moved: {tag}")
            break
    return required


def _qualified_source(
    reader: GitSource, evidence: str, paths: set[str], path: str, manifest: dict
) -> str | None:
    root = path.removesuffix("/manifest.json")
    adoption = f"{root}/adoption.json"
    if root.startswith("current/") and adoption in paths:
        identity = adopted_qualification(
            manifest,
            json.loads(reader.read(evidence, f"{root}/tests/verification.json")),
            json.loads(reader.read(evidence, adoption)),
        )
        return identity["source_sha"]
    return manifest.get("source_sha")


def _source_sha(value: str) -> str:
    if not isinstance(value, str) or not _SHA.fullmatch(value):
        raise ValueError(f"Invalid snapshot source commit: {value}")
    return value


def _optional_candidate(reader: GitSource, repo: Path) -> None:
    build = reader.revision("refs/remotes/origin/build/test")
    if build is None or "owner.json" not in reader.files(build):
        return
    owner = json.loads(reader.read(build, "owner.json"))
    if owner.get("status") != "published":
        return
    sha = _source_sha(owner["merge_sha"])
    if reader.revision(sha) is None:
        try:
            _fetch(repo, [sha])
        except subprocess.CalledProcessError:
            print(
                "Published PR source unavailable by exact SHA; existing stale policy applies"
            )


def _fetch(repo: Path, refspecs: list[str], *, partial: bool = False) -> None:
    if refspecs:
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "--filter=blob:none" if partial else "--no-filter",
            "origin",
            *refspecs,
        )


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
