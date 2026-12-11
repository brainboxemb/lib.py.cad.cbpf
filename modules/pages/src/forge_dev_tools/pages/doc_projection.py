"""Stage a documentation lane without publishing refs or running CAD."""

import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path, PurePosixPath

from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource


def main() -> None:
    """Stage an independent stable/development documentation candidate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lane", choices=("main", "dev"), required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--independent", action="store_true")
    parser.add_argument("--current-only", action="store_true")
    args = parser.parse_args()
    project_lane(
        GitSource(args.root),
        args.repository,
        args.lane,
        args.out,
        independent=args.independent,
        current_only=args.current_only,
    )


def project_lane(
    reader: GitSource,
    repository: str,
    lane: str,
    output: Path,
    *,
    independent: bool = False,
    current_only: bool = False,
) -> dict[str, object]:
    """Stage exact text inputs and existing generated Pages content.

    The controlled text represents source HEAD, not qualified geometry.
    Agent records retain their original source identity, even when stale.
    """
    if lane not in {"main", "dev"}:
        raise ValueError(f"Unknown stable documentation lane: {lane}")
    if output.exists() or output.is_symlink():
        raise ValueError("Documentation destination must not exist")
    refs = _inputs(reader, lane, independent=independent)
    source = refs[lane]
    if source is None or refs["renderer"] is None:
        raise ValueError("Missing documentation source or renderer identity")
    if current_only and not independent:
        raise ValueError("Current-only projection requires an independent lane")
    if independent and refs["renderer"] != source:
        raise ValueError("Independent projection requires its own source checkout")
    if not independent and refs["dev"] is None:
        raise ValueError("Missing development source identity")
    build = refs[f"build/{lane}"]
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".doc-projection-", dir=output.parent
    ) as directory:
        staged = Path(directory) / "projection"
        staged.mkdir()
        SiteGenerator(reader, repository).generate_lane(
            lane,
            staged / "content",
            staged / "history-content",
            data_root=staged / "data",
            independent=independent,
            include_history=not current_only,
        )
        for path in sorted(reader.files(source)):
            if _controlled(path):
                _copy_text(reader, source, path, staged / "source")
        agent = None
        if lane == "dev" and build is not None:
            files = set(reader.files(build))
            if "agent/manifest.json" in files:
                metadata = json.loads(reader.read(build, "agent/manifest.json"))
                identity = metadata.get("source_sha")
                if not isinstance(identity, str) or not re.fullmatch(
                    r"[0-9a-f]{40}", identity
                ):
                    raise ValueError("Invalid agent source identity")
                for path in sorted(files):
                    if path.startswith("agent/") and path.endswith((".md", ".json")):
                        _copy_text(reader, build, path, staged)
                agent = {
                    "source_sha": identity,
                    "build_sha": build,
                    "stale": identity != source,
                }
        manifest = {
            "schema": 1,
            "kind": "documentation-projection",
            "repository": repository,
            "lane": lane,
            "inputs": refs,
            "agent": agent,
        }
        if current_only:
            manifest["scope"] = "current"
        (staged / "manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        if refs != _inputs(reader, lane, independent=independent):
            raise RuntimeError("Documentation inputs moved during projection")
        if output.exists() or output.is_symlink():
            raise ValueError("Documentation destination appeared during projection")
        shutil.move(str(staged), str(output))
    return manifest


def project_test(
    reader: GitSource, repository: str, build: str, output: Path
) -> dict[str, object]:
    """Stage a test projection of an unpublished, exact evidence commit.

    The trusted slot publisher prepares the current base ref and commits
    the evidence and documentation trees atomically after freshness checks.
    """
    if not output.is_dir() or output.is_symlink() or any(output.iterdir()):
        raise ValueError("Test documentation destination must be empty")
    if not re.fullmatch(r"[a-f0-9]{40}", build) or reader.revision(build) != build:
        raise ValueError("Invalid staged test evidence revision")
    renderer = reader.revision("HEAD")
    if renderer is None:
        raise ValueError("Missing test renderer identity")
    owner = json.loads(reader.read(build, "owner.json"))
    if not isinstance(owner, dict) or owner.get("status") not in {
        "unclaimed",
        "conflict",
        "ineligible",
        "waiting",
        "published",
    }:
        raise ValueError("Invalid shared test owner")
    inputs = {"build/test": build, "renderer": renderer}
    if "base" in owner:
        base = owner["base"]
        if base not in {"main", "dev"}:
            raise ValueError("Invalid test base lane")
        base_sha = reader.revision(f"refs/remotes/origin/{base}")
        if base_sha is None:
            raise ValueError("Missing current test base identity")
        inputs[base] = base_sha
    elif owner["status"] in {"published", "waiting"}:
        raise ValueError("Missing test base lane")

    SiteGenerator(reader, repository).generate_lane(
        "test",
        output / "content",
        output / "history-content",
        test_build=build,
        independent=True,
    )
    source_available = False
    if owner["status"] == "published":
        source = owner.get("merge_sha")
        if not isinstance(source, str) or not re.fullmatch(r"[a-f0-9]{40}", source):
            raise ValueError("Invalid tested source identity")
        source_available = reader.revision(source) == source
        if source_available:
            for path in sorted(reader.files(source)):
                if _controlled(path):
                    _copy_text(reader, source, path, output / "source")
    manifest = {
        "schema": 1,
        "kind": "documentation-projection",
        "repository": repository,
        "lane": "test",
        "inputs": inputs,
        "agent": None,
        "owner": owner,
        "source_available": source_available,
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest


def _inputs(
    reader: GitSource, lane: str, *, independent: bool = False
) -> dict[str, str | None]:
    names = {lane, f"build/{lane}"}
    if not independent:
        names.add("dev")
    refs = {
        name: reader.revision(f"refs/remotes/origin/{name}") for name in sorted(names)
    }
    refs["renderer"] = reader.revision("HEAD")
    for value in refs.values():
        if value is not None and not re.fullmatch(r"[0-9a-f]{40}", value):
            raise ValueError("Invalid documentation input identity")
    return refs


def _controlled(path: str) -> bool:
    return path in {
        "README.md",
        "model-authoring.md",
        "api-bindings.yml",
        "api-concepts.yml",
    } or (
        path.startswith(("api/", "docs/dhf/"))
        and not path.startswith("docs/dhf/history/")
        and path.endswith((".md", ".yml", ".yaml", ".json"))
    )


def _copy_text(reader: GitSource, revision: str, path: str, output: Path) -> None:
    relative = PurePosixPath(path)
    if (
        relative.is_absolute()
        or "\\" in path
        or any(
            part in {"..", ".git"} or part.startswith(".") for part in relative.parts
        )
    ):
        raise ValueError(f"Unsafe documentation path: {path}")
    target = output.joinpath(*relative.parts)
    target.parent.mkdir(parents=True, exist_ok=True)
    data = reader.read_bytes(revision, path)
    data.decode("utf-8")  # Documentation inputs must be text, not native binaries.
    target.write_bytes(data)


if __name__ == "__main__":
    main()
