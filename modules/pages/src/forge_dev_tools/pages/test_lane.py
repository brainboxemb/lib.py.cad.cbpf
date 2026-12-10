"""Stable TEST command and single-file read-only candidate rendering driver."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any

from forge_dev_tools.pages.git_source import GitSource

_TARGETS = ("refs/heads/build/test", "refs/heads/doc/test")


def main() -> None:
    """Execute one isolated stage of the existing TEST publication workflow."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("wake", "prepare", "render", "publish"))
    args = parser.parse_args()
    root = Path.cwd()
    repository = os.environ["GITHUB_REPOSITORY"]
    temporary = Path(os.environ["RUNNER_TEMP"])
    if args.operation == "wake":
        from forge_dev_tools.pages.inputs.test_evidence import ClaimEvidenceSource
        from forge_dev_tools.pages.workflow.test_slot import should_refresh

        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        claim = ClaimEvidenceSource(repository, root).claim()
        refresh = "true" if should_refresh(event, claim) else "false"
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            output.write(f"refresh={refresh}\n")
    elif args.operation == "prepare":
        from forge_dev_tools.pages.workflow.test_slot import prepare

        preparation = temporary / "test-preparation"
        context = prepare(root, repository, preparation)
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            output.write(f"renderer_sha={context['renderer']}\n")
            output.write(f"context_sha256={_sha256(preparation / 'context.json')}\n")
    elif args.operation == "render":
        render(
            root,
            repository,
            temporary / "test-preparation",
            os.environ["TEST_CONTEXT_SHA256"],
        )
    else:
        from forge_dev_tools.pages.workflow.test_slot import publish

        publish(
            root,
            repository,
            temporary / "test-preparation",
            temporary / "test-documents",
            temporary / "lane-site",
            os.environ["TEST_CONTEXT_SHA256"],
        )


def render(root: Path, repository: str, preparation: Path, context_sha256: str) -> None:
    """Generate documents and HTML with the selected read-only checkout."""
    # These imports resolve to the selected source's installed modules.
    from forge_dev_tools.pages.doc_projection import project_test
    from forge_dev_tools.pages.site_build import render_lane

    context = _context(preparation, repository, context_sha256)
    if _git(root, "rev-parse", "HEAD") != context["renderer"]:
        raise RuntimeError("TEST checkout differs from the prepared renderer")
    _import_evidence(root, preparation, context)
    for ref, sha in context["guards"].items():
        name = ref.removeprefix("refs/heads/")
        _git(
            root,
            "fetch",
            "--depth=1",
            "--no-tags",
            "origin",
            f"+{ref}:refs/remotes/origin/{name}",
        )
        if _git(root, "rev-parse", f"refs/remotes/origin/{name}") != sha:
            raise RuntimeError("TEST base moved before rendering")
    projection = root / "build/projection"
    projection.mkdir(parents=True)
    project_test(GitSource(root), repository, context["build"], projection)
    _validate_projection(projection, context)
    render_lane(root / "site", projection, root / "build/lane", "test")


def _import_evidence(root: Path, preparation: Path, context: dict[str, Any]) -> None:
    with (preparation / "evidence.pack").open("rb") as stream:
        subprocess.run(
            ["git", "index-pack", "--stdin"], cwd=root, stdin=stream, check=True
        )
    reader = GitSource(root)
    build = context["build"]
    if reader.revision(build) != build or (
        json.loads(reader.read(build, "owner.json")) != context["owner"]
    ):
        raise RuntimeError("Prepared TEST evidence identity differs")


def _context(preparation: Path, repository: str, context_sha256: str) -> dict[str, Any]:
    manifest = preparation / "context.json"
    if _sha256(manifest) != context_sha256:
        raise ValueError("Trusted TEST preparation digest differs")
    context = json.loads(manifest.read_text(encoding="utf-8"))
    if _sha256(preparation / "evidence.pack") != context["pack_sha256"]:
        raise ValueError("Trusted TEST evidence pack digest differs")
    owner = context["owner"]
    if (
        context["repository"] != repository
        or set(context["targets"]) != set(_TARGETS)
        or set(context["guards"])
        not in (set(), {"refs/heads/main"}, {"refs/heads/dev"})
        or owner["status"]
        not in {"unclaimed", "conflict", "ineligible", "waiting", "published"}
    ):
        raise ValueError("Invalid TEST preparation identity")
    values = [
        context["trusted"],
        context["renderer"],
        context["build"],
        *context["guards"].values(),
        *(sha for sha in context["targets"].values() if sha is not None),
    ]
    if any(
        not isinstance(sha, str) or not re.fullmatch(r"[a-f0-9]{40}", sha)
        for sha in values
    ):
        raise ValueError("Invalid TEST preparation revision")
    if context["renderer"] != (
        owner["merge_sha"] if owner["status"] == "published" else context["trusted"]
    ):
        raise ValueError("TEST renderer does not match the selected source")
    base = owner.get("base")
    expected_guards = {f"refs/heads/{base}": owner["base_sha"]} if base else {}
    if context["guards"] != expected_guards:
        raise ValueError("Invalid TEST base identity")
    return context


def _validate_projection(projection: Path, context: dict[str, Any]) -> None:
    _safe_tree(projection)
    manifest = json.loads((projection / "manifest.json").read_text(encoding="utf-8"))
    inputs = {"build/test": context["build"], "renderer": context["renderer"]}
    inputs.update(
        {ref.removeprefix("refs/heads/"): sha for ref, sha in context["guards"].items()}
    )
    if (
        manifest.get("schema") != 1
        or manifest.get("kind") != "documentation-projection"
        or manifest.get("repository") != context["repository"]
        or manifest.get("lane") != "test"
        or manifest.get("inputs") != inputs
        or manifest.get("owner") != context["owner"]
        or manifest.get("source_available")
        is not (context["owner"]["status"] == "published")
    ):
        raise ValueError("TEST projection differs from prepared evidence")
    if not {path.name for path in projection.iterdir()} <= {
        "manifest.json",
        "content",
        "data",
        "source",
    }:
        raise ValueError("Unexpected TEST projection root")
    content = projection / "content"
    if not (content / "test/_index.md").is_file() or {
        path.name for path in content.iterdir()
    } != {"test"}:
        raise ValueError("Invalid TEST projection namespace")


def _safe_tree(root: Path) -> None:
    if (
        not root.is_dir()
        or root.is_symlink()
        or any(
            path.is_symlink()
            or path.name.lower() in {".git", ".gitattributes", ".gitmodules"}
            or not (path.is_dir() or path.is_file())
            for path in root.rglob("*")
        )
    ):
        raise ValueError("Unsafe TEST publication input")


def _sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


if __name__ == "__main__":
    main()
