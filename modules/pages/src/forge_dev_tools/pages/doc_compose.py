"""Read only document branches and compose the existing Pages input paths."""

import argparse
import json
import re
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any

from forge_dev_tools.pages.git_snapshot import remote_refs as snapshot_refs
from forge_dev_tools.pages.git_source import GitSource

LANES = ("main", "dev", "test")
REFS = (
    "main",
    "dev",
    "build/main",
    "build/dev",
    "build/test",
    "doc/main",
    "doc/dev",
    "doc/test",
)


def main() -> None:
    """Capture remote identities, fetch only documents and compose a site."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--lane", choices=LANES)
    parser.add_argument("--doc-sha")
    parser.add_argument("--current-only", action="store_true")
    args = parser.parse_args()
    if args.current_only and args.lane not in {"main", "dev"}:
        parser.error("--current-only requires main or dev lane")
    if args.lane:
        lane_refs = compose_lane(
            args.root,
            args.repository,
            args.lane,
            args.out,
            doc_sha=args.doc_sha,
            current_only=args.current_only,
        )
        print(json.dumps(lane_refs, sort_keys=True))
        return
    if args.doc_sha is not None:
        parser.error("--doc-sha requires --lane")
    expected = prepare_documents(args.root)
    compose_documents(args.root, args.repository, expected, args.out)
    print(
        json.dumps({name: sha or "" for name, sha in expected.items()}, sort_keys=True)
    )


def prepare_documents(repo: Path) -> dict[str, str | None]:
    """Resolve source/build identities without fetching their Git objects."""
    expected = remote_refs(repo)
    for lane in LANES:
        ref = f"doc/{lane}"
        _git(
            repo,
            "fetch",
            "--depth=1",
            "--no-tags",
            "origin",
            f"+refs/heads/{ref}:refs/remotes/origin/{ref}",
        )
        actual = _git(repo, "rev-parse", f"refs/remotes/origin/{ref}")
        if actual != expected[ref]:
            raise RuntimeError(f"Documentation tip moved: {ref}")
    if remote_refs(repo) != expected:
        raise RuntimeError("Publication inputs moved during document fetch")
    return expected


def remote_refs(repo: Path) -> dict[str, str | None]:
    """Read the exact branch tips required by the document-based renderer."""
    result: dict[str, str | None] = dict.fromkeys(REFS)
    output = _git(
        repo, "ls-remote", "--refs", "origin", *(f"refs/heads/{ref}" for ref in REFS)
    )
    for line in output.splitlines():
        sha, ref = line.split()
        name = ref.removeprefix("refs/heads/")
        if name not in result or not re.fullmatch(r"[a-f0-9]{40}", sha):
            raise ValueError(f"Invalid publication ref: {ref}")
        result[name] = sha
    for name in ("main", "dev", "build/test", *(f"doc/{lane}" for lane in LANES)):
        if result[name] is None:
            raise ValueError(f"Missing publication ref: {name}")
    return result


def compose_documents(
    repo: Path,
    repository: str,
    expected: dict[str, str | None],
    output: Path,
) -> None:
    """Stage exact, disjoint current/history/data inputs; no rendering."""
    if set(expected) != set(REFS):
        raise ValueError("Incomplete publication input identities")
    if output.exists() or output.is_symlink():
        raise ValueError("Pages destination must not exist")
    reader = GitSource(repo)
    if reader.revision("HEAD") != expected["main"]:
        raise RuntimeError("Document composition requires current trusted main")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".doc-compose-", dir=output.parent
    ) as directory:
        temporary = Path(directory)
        staged = temporary / "site"
        staged.mkdir()
        for lane in LANES:
            revision = expected[f"doc/{lane}"]
            if revision is None:
                raise ValueError(f"Missing document lane: {lane}")
            if reader.revision(f"refs/remotes/origin/doc/{lane}") != revision:
                raise RuntimeError(f"Local documentation tip differs: {lane}")
            manifest = json.loads(reader.read(revision, "manifest.json"))
            _validate_manifest(manifest, repository, lane, expected)
            _copy_lane(repo, revision, lane, temporary, staged)
            if lane == "dev":
                _agent_links(reader, revision, repository, manifest, staged)
        for path in (
            "content/_index.md",
            "content/dev/_index.md",
            "content/pr/_index.md",
            "history-content/main/_index.md",
            "history-content/dev/_index.md",
        ):
            if not (staged / path).is_file():
                raise ValueError(f"Missing projected Pages input: {path}")
        if remote_refs(repo) != expected:
            raise RuntimeError("Publication inputs moved during composition")
        if output.exists() or output.is_symlink():
            raise ValueError("Pages destination appeared during composition")
        shutil.move(str(staged), str(output))


def compose_lane(
    repo: Path,
    repository: str,
    lane: str,
    output: Path,
    *,
    doc_sha: str | None = None,
    current_only: bool = False,
) -> dict[str, str]:
    """Read exactly one published projection, with its own freshness boundary."""
    if lane not in LANES or output.exists() or output.is_symlink():
        raise ValueError("Invalid lane composition destination")
    doc = f"doc/{lane}"
    target = f"refs/heads/{doc}"
    build = f"build/{lane}"
    names = {doc, build} | ({lane} if lane != "test" else set())
    refs = snapshot_refs(repo, tuple(f"refs/heads/{name}" for name in sorted(names)))
    revision = refs[target]
    if revision is None or (doc_sha is not None and revision != doc_sha):
        raise RuntimeError("Documentation lane tip differs")
    _git(
        repo,
        "fetch",
        "--depth=1",
        "--no-tags",
        "origin",
        f"+{target}:refs/remotes/origin/{doc}",
    )
    reader = GitSource(repo)
    if reader.revision(f"refs/remotes/origin/{doc}") != revision:
        raise RuntimeError("Documentation lane moved during fetch")
    manifest = json.loads(reader.read(revision, "manifest.json"))
    inputs = manifest.get("inputs")
    if (
        manifest.get("schema") != 1
        or manifest.get("kind") != "documentation-projection"
        or manifest.get("repository") != repository
        or manifest.get("lane") != lane
        or not isinstance(inputs, dict)
        or not isinstance(inputs.get("renderer"), str)
        or not re.fullmatch(r"[a-f0-9]{40}", inputs["renderer"])
    ):
        raise ValueError("Invalid lane projection manifest")
    if current_only and lane == "test":
        raise ValueError("Current-only composition requires main or dev")
    if manifest.get("scope", "full") != ("current" if current_only else "full"):
        raise ValueError("Documentation projection scope differs")
    if lane == "test":
        owner = manifest.get("owner")
        if not isinstance(owner, dict) or owner.get("status") not in {
            "unclaimed",
            "conflict",
            "ineligible",
            "waiting",
            "published",
        }:
            raise ValueError("Invalid test owner identity")
        base = owner.get("base")
        if base is not None:
            if base not in {"main", "dev"}:
                raise ValueError("Invalid test base identity")
            names.add(base)
            ref = f"refs/heads/{base}"
            refs.update(snapshot_refs(repo, (ref,)))
        elif owner["status"] in {"published", "waiting"}:
            raise ValueError("Missing test base identity")
    elif inputs.get("renderer") != inputs.get(lane) or (
        reader.revision("HEAD") != inputs.get(lane)
    ):
        raise ValueError("Lane renderer must match its own source")
    expected = {name: refs[f"refs/heads/{name}"] for name in names if name != doc}
    if (
        inputs != {**expected, "renderer": inputs["renderer"]}
        or (lane == "test" and expected[build] is None)
        or (lane != "test" and expected[lane] is None)
    ):
        raise RuntimeError("Stale documentation lane projection")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".lane-compose-", dir=output.parent
    ) as directory:
        temporary = Path(directory)
        staged = temporary / "projection"
        staged.mkdir()
        _copy_lane(
            repo,
            revision,
            lane,
            temporary,
            staged,
            independent=True,
            current_only=current_only,
        )
        if current_only:
            folder = staged / "content"
            if lane == "dev":
                folder /= "dev"
            if any((folder / route).exists() for route in ("history", "steps")):
                raise ValueError("Current projection overlaps history")
        if lane == "dev":
            _agent_links(reader, revision, repository, manifest, staged)
        if snapshot_refs(repo, tuple(refs)) != refs:
            raise RuntimeError("Lane inputs moved during composition")
        if output.exists() or output.is_symlink():
            raise ValueError("Lane destination appeared during composition")
        shutil.move(str(staged), str(output))
    return {name: refs[f"refs/heads/{name}"] or "" for name in sorted(names)}


def _agent_links(
    reader: GitSource,
    revision: str,
    repository: str,
    manifest: dict[str, Any],
    staged: Path,
) -> None:
    """Relocate only copied reader records, retaining immutable raw evidence."""
    data_path = staged / "data/forge/developer/dev.json"
    if not data_path.is_file():
        return
    agent = manifest.get("agent")
    if agent is None:
        return
    data = json.loads(data_path.read_text(encoding="utf-8"))
    copied = json.loads(reader.read(revision, "agent/manifest.json"))
    build = manifest["inputs"]["build/dev"]
    if (
        agent.get("build_sha") != build
        or agent.get("source_sha") != copied.get("source_sha")
        or agent.get("source_sha") != data.get("source_sha")
        or agent.get("stale") != (data.get("source_sha") != manifest["inputs"]["dev"])
    ):
        raise ValueError("Copied agent identity differs from developer data")
    files = set(reader.files(revision))
    old = f"https://github.com/{repository}/blob/{build}/"
    new = f"https://github.com/{repository}/blob/{revision}/"
    links = [(data, "bundle_link", "agent/index.md")]
    baseline = data.get("accepted_baseline")
    if isinstance(baseline, dict) and "index_link" in baseline:
        links.append((baseline, "index_link", "agent/evidence/index.json"))
    for record, key, path in links:
        if path not in files or record.get(key) != old + path:
            raise ValueError(f"Invalid copied agent reader link: {path}")
        record[key] = new + path
    data["projection_link"] = new + "manifest.json"
    if isinstance(baseline, dict) and "index_link" in baseline:
        baseline["evidence_root_link"] = f"https://github.com/{repository}/tree/{build}"
    data_path.write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def _validate_manifest(
    manifest: dict[str, Any],
    repository: str,
    lane: str,
    expected: dict[str, str | None],
) -> None:
    if (
        manifest.get("schema") != 1
        or manifest.get("kind") != "documentation-projection"
        or manifest.get("repository") != repository
        or manifest.get("lane") != lane
    ):
        raise ValueError(f"Invalid document manifest: {lane}")
    if lane == "test":
        owner = manifest.get("owner")
        if not isinstance(owner, dict) or owner.get("status") not in {
            "unclaimed",
            "conflict",
            "ineligible",
            "waiting",
            "published",
        }:
            raise ValueError("Missing or invalid test owner identity")
        names = {"build/test"}
        if "base" in owner:
            base = owner["base"]
            if base not in {"main", "dev"}:
                raise ValueError("Invalid test base lane")
            names.add(base)
        elif owner["status"] in {"published", "waiting"}:
            raise ValueError("Missing test base identity")
    else:
        names = {lane, "dev", f"build/{lane}"}
    inputs = {name: expected[name] for name in names}
    inputs["renderer"] = expected["main"]
    if manifest.get("inputs") != inputs:
        raise RuntimeError(f"Stale documentation projection: {lane}")


def _copy_lane(
    repo: Path,
    revision: str,
    lane: str,
    temporary: Path,
    staged: Path,
    *,
    independent: bool = False,
    current_only: bool = False,
) -> None:
    """Archive only published content/data paths, never agent or source trees."""
    roots = set(_git(repo, "ls-tree", "--name-only", revision).splitlines())
    if not roots <= {
        "manifest.json",
        "content",
        "history-content",
        "data",
        "source",
        "agent",
    }:
        raise ValueError(f"Unexpected document root in {lane}")
    if current_only and "history-content" in roots:
        raise ValueError("Current projection contains history content")
    selected = sorted(roots & {"content", "history-content", "data"})
    if "content" not in selected:
        raise ValueError(f"Missing document content: {lane}")
    archive = temporary / f"{lane}.tar"
    _git(
        repo,
        "archive",
        "--format=tar",
        f"--output={archive.resolve()}",
        revision,
        "--",
        *selected,
    )
    with tarfile.open(archive, "r:") as bundle:
        for member in bundle:
            path = PurePosixPath(member.name)
            if (
                path.is_absolute()
                or "\\" in member.name
                or any(
                    part in {"..", ".git"} or part.startswith(".")
                    for part in path.parts
                )
            ):
                raise ValueError(f"Unsafe documentation path: {member.name}")
            if member.isdir():
                continue
            if not member.isfile() or not _owned(lane, path, independent=independent):
                raise ValueError(f"Unexpected document input in {lane}: {path}")
            target = staged.joinpath(*path.parts)
            if target.exists():
                raise ValueError(f"Duplicate document input: {path}")
            target.parent.mkdir(parents=True, exist_ok=True)
            source = bundle.extractfile(member)
            if source is None:
                raise ValueError(f"Missing archived document: {path}")
            with source, target.open("xb") as destination:
                shutil.copyfileobj(source, destination)


def _owned(lane: str, path: PurePosixPath, *, independent: bool = False) -> bool:
    parts = path.parts
    if len(parts) < 2:
        return False
    if parts[0] == "content":
        if lane == "main":
            return parts[1] not in {
                "dev",
                "pr",
                "test",
                "candidate-specification-preview",
            }
        allowed = (
            {"dev"} if lane == "dev" else {"pr", "test"} if independent else {"pr"}
        )
        return len(parts) >= 3 and parts[1] in allowed
    if parts[0] == "history-content":
        return lane != "test" and len(parts) >= 3 and parts[1] == lane
    return (
        path.as_posix()
        in {
            "main": {"data/forge/modeling/main.json"},
            "dev": {"data/forge/modeling/dev.json", "data/forge/developer/dev.json"},
            "test": set(),
        }[lane]
    )


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
