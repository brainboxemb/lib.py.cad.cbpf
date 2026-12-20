"""Read-only Pages preview orchestration using the existing rendering APIs."""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from forge_dev_tools.evidence_archive import step_evidence_name
from forge_dev_tools.layout import step_name
from forge_dev_tools.pages.chapter_audit import audit_chapters
from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.family_compatibility import compare_families
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.link_audit import audit as audit_links
from forge_dev_tools.pages.reader_audit import audit_readers
from forge_dev_tools.pages.site_build import render, render_lane

_CANDIDATE = "candidate-specification-preview"


def main() -> None:
    """Execute one read-only preview operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "operation",
        choices=(
            "templates",
            "family",
            "markdown",
            "candidate",
            "render",
            "lanes",
            "target",
        ),
    )
    operation = parser.parse_args().operation
    root = Path.cwd()
    repository = os.environ["GITHUB_REPOSITORY"]
    current_only = os.environ.get("CURRENT_ONLY") == "true"
    if operation == "templates":
        verify_templates(root, repository)
    elif operation == "family":
        verify_family_compatibility(root, repository)
    elif operation == "markdown":
        generate_markdown(root, repository, current_only=current_only)
    elif operation == "candidate":
        generate_candidate(root, repository)
    elif operation == "render":
        render_preview(root, repository, current_only=current_only)
    elif operation == "lanes":
        verify_lanes(root)
    else:
        verify_target(root, repository, os.environ["BASE_LANE"])


def verify_templates(root: Path, repository: str) -> None:
    """Build the source-only candidate, agent bundle and reader proof."""
    build = root / "build/site"
    _copy_fixture(root, build)
    _specification(
        root,
        repository,
        build / "content" / _CANDIDATE,
        "--data-out",
        str(build / "data"),
        "--developer-preview",
        "--agent-out",
        str(root / "build/agent"),
    )
    render(root / "site", build, current_only=True)
    _audit_chapters(root, build, repository)
    candidate = build / "public" / _CANDIDATE
    _require_page(candidate / "specifications/solid-modeling/index.html")
    _require_page(
        candidate / "developer/topics/primitives3d-box/index.html",
        "SPEC-BOX-DIMENSIONS",
    )
    _require_page(candidate / "developer/tests/index.html", "TEST-BOX-NATIVE-GEOMETRY")
    for key, phrase in (
        ("architecture", "Source layout and ownership"),
        ("software", "Package boundaries"),
        ("workflow", "CI implementation and ownership"),
        ("documentation", "Documentation source ownership"),
        ("testing", "Test boundaries"),
        ("traceability", "Authorities and relationships"),
    ):
        _require_page(candidate / f"developer/guides/{key}/index.html", phrase)
    _require_page(candidate / "developer/index.html", "CI architecture")
    _require_page(
        candidate / "developer/guides/architecture/index.html",
        'href="../software/"',
        'href="../workflow/#continuous-integration-ci"',
    )
    for subtree in ("developer", "specifications"):
        _audit_links(build, repository, f"{_CANDIDATE}/{subtree}")


def verify_family_compatibility(root: Path, repository: str) -> None:
    """Compare the actual legacy and current family routes for the same source."""
    reference = root / "build/family-reference"
    candidate = root / "build/site"
    _copy_fixture(root, reference)
    _specification(root, repository, reference / "content" / _CANDIDATE)
    render(root / "site", reference, current_only=True)
    payload = json.loads(
        (candidate / "data/forge/modeling/candidate.json").read_text(encoding="utf-8")
    )
    keys = [family["key"] for family in payload["specifications"]["families"]]
    errors = compare_families(
        reference / "public" / _CANDIDATE / "specifications",
        candidate / "public" / _CANDIDATE / "specifications",
        keys,
    )
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Rendered family compatibility passed: {len(keys)} family routes")


def generate_markdown(root: Path, repository: str, *, current_only: bool) -> None:
    """Generate the selected published content without CAD or publication."""
    build = root / "build/site"
    SiteGenerator(GitSource(root), repository).generate(
        build / "content",
        build / "history-content",
        data_root=build / "data",
        include_history=not current_only,
    )


def generate_candidate(root: Path, repository: str) -> None:
    """Render the candidate using optional exact run evidence or source alone."""
    if not any(
        (root / path).is_dir()
        for path in ("docs/dhf/specifications", "docs/specifications")
    ):
        return
    build = root / "build/site"
    evidence = Path(os.environ["RUNNER_TEMP"]) / "forge-specification-preview-evidence"
    evidence.mkdir(parents=True, exist_ok=True)
    args = _candidate_evidence(root, repository, evidence)
    _specification(
        root,
        repository,
        build / "content" / _CANDIDATE,
        "--data-out",
        str(build / "data"),
        *args,
    )


def render_preview(root: Path, repository: str, *, current_only: bool) -> None:
    """Render the selected scope and retain all current reader and link checks."""
    build = root / "build/site"
    if current_only:
        print("Current-only PR preview; historical publication is outside this scope.")
    render(root / "site", build, repo=root, current_only=current_only)
    _audit_chapters(root, build, repository)
    public = build / "public"
    _require_page(public / "index.html")
    _require_page(public / "dev/index.html", "Development")
    _require_page(public / "pr/index.html")
    candidate = public / _CANDIDATE
    if not (build / "content" / _CANDIDATE / "_index.md").is_file():
        return
    _require_page(candidate / "specifications/index.html")
    _audit_links(build, repository, f"{_CANDIDATE}/specifications")
    if (candidate / "modeling-guide").is_dir():
        _require_page(candidate / "modeling-guide/index.html", 'class="forge-route"')
        _require_page(candidate / "index.html", 'href="modeling-guide/"')
        _audit_links(build, repository, f"{_CANDIDATE}/modeling-guide")
    box = candidate / "specifications/primitives3d/box/index.html"
    if box.is_file():
        _require_page(
            box,
            "SPEC-BOX-GEOMETRY",
            "VER-BOX-NATIVE-GEOMETRY",
            "TEST-BOX-NATIVE-GEOMETRY",
        )


def verify_lanes(root: Path) -> None:
    """Render three isolated current lanes and retain their actual browser inputs."""
    build = root / "build/site"
    for lane in ("main", "dev", "test"):
        proof = root / "build/lane-proofs" / lane
        projection = proof / "projection"
        _project_lane(build, projection, lane)
        render_lane(
            root / "site", projection, proof / "render", lane, current_only=True
        )
        public = proof / "render/public"
        review = root / "build/homepage-review" / lane
        review.mkdir(parents=True)
        for file in public.iterdir():
            if file.is_file():
                shutil.copy2(file, review / file.name)
        for folder in ("css", "js"):
            shutil.copytree(public / folder, review / folder)


def verify_target(root: Path, repository: str, lane: str) -> None:
    """Review only the target lane and the proposed source, without other live lanes."""
    from forge_dev_tools.pages.git_snapshot import stage
    from forge_dev_tools.pages.prepare_checkout import prepare_checkout

    if lane not in {"main", "dev"}:
        raise ValueError("Invalid preview target lane")
    prepare_checkout(root, lane=lane, current_only=True)
    generator = SiteGenerator(GitSource(root), repository)
    proofs = root / "build/lane-proofs"
    projection = proofs / lane / "projection"
    generator.generate_lane(
        lane,
        projection / "content",
        projection / "history-content",
        data_root=projection / "data",
        independent=True,
        include_history=False,
    )
    render_lane(
        root / "site", projection, proofs / lane / "render", lane, current_only=True
    )
    # A status-only fixture exercises the TEST template without reading or
    # taking over the live shared claim.
    evidence = proofs / "test/evidence"
    evidence.mkdir(parents=True)
    (evidence / "owner.json").write_text(
        json.dumps({"status": "unclaimed", "claims": []}), encoding="utf-8"
    )
    build = stage(root, evidence, None, "test: isolated status preview")
    projection = proofs / "test/projection"
    generator.generate_lane(
        "test",
        projection / "content",
        projection / "history-content",
        test_build=build,
        independent=True,
        include_history=False,
    )
    render_lane(
        root / "site", projection, proofs / "test/render", "test", current_only=True
    )
    for selected in (lane, "test"):
        public = proofs / selected / "render/public"
        review = root / "build/homepage-review" / selected
        review.mkdir(parents=True)
        for file in public.iterdir():
            if file.is_file():
                shutil.copy2(file, review / file.name)
        for folder in ("css", "js"):
            shutil.copytree(public / folder, review / folder)

    # The candidate reader uses the existing source-only fixture for the
    # other routes and may use matching CI evidence for its own records.
    _copy_fixture(root, root / "build/site")
    generate_candidate(root, repository)
    render_preview(root, repository, current_only=True)

    public = root / "build/target-preview/public"
    destination = public if lane == "main" else public / "dev"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(proofs / lane / "render/public"), str(destination))


def _candidate_evidence(root: Path, repository: str, evidence: Path) -> list[str]:
    """Resolve the exact producer attempt; missing product evidence is source-only."""
    try:
        parent = os.environ.get("PARENT_RUN", "")
        expected_attempt = None
        if parent:
            if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", parent):
                return []
            run_id, attempt = parent.split(":")
            expected_attempt = int(attempt)
        else:
            run = subprocess.run(
                [
                    "gh",
                    "run",
                    "list",
                    "--repo",
                    repository,
                    "--workflow",
                    "ci.yml",
                    "--commit",
                    os.environ["PR_HEAD_SHA"],
                    "--event",
                    "pull_request",
                    "--status",
                    "completed",
                    "--json",
                    "databaseId",
                    "--jq",
                    ".[0].databaseId // empty",
                    "--limit",
                    "5",
                ],
                cwd=root,
                stdout=subprocess.PIPE,
                text=True,
                check=False,
            )
            run_id = run.stdout.strip()
            if run.returncode or not run_id.isdecimal():
                return []
        metadata = json.loads(
            subprocess.check_output(
                ["gh", "api", f"repos/{repository}/actions/runs/{run_id}"],
                cwd=root,
                text=True,
            )
        )
        if (
            not isinstance(metadata, dict)
            or metadata.get("id") != int(run_id)
            or metadata.get("path") != ".github/workflows/ci.yml"
            or metadata.get("head_sha") != os.environ["PR_HEAD_SHA"]
            or (metadata.get("head_repository") or {}).get("full_name") != repository
            or metadata.get("event") != "pull_request"
            or metadata.get("status") != "completed"
            or (
                expected_attempt is not None
                and metadata["run_attempt"] != expected_attempt
            )
        ):
            return []
        downloaded = subprocess.run(
            [
                "gh",
                "run",
                "download",
                run_id,
                "--repo",
                repository,
                "--name",
                step_evidence_name(metadata["run_attempt"]),
                "--dir",
                str(evidence),
            ],
            cwd=root,
            check=False,
        )
        if downloaded.returncode:
            return []
    except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError):
        return []
    return ["--evidence", str(evidence / step_name(root)), "--run-id", run_id]


def _specification(root: Path, repository: str, output: Path, *args: str) -> None:
    # The specification entry point also owns developer bundle preparation.
    subprocess.run(
        [
            sys.executable,
            "-m",
            "forge_dev_tools.pages.specification_preview",
            "--root",
            str(root),
            "--out",
            str(output),
            "--repository",
            repository,
            *args,
        ],
        cwd=root,
        check=True,
    )


def _copy_fixture(root: Path, build: Path) -> None:
    shutil.copytree(
        root / "modules/pages/tests/fixtures/current-content",
        build / "content",
        dirs_exist_ok=True,
    )


def _audit_chapters(root: Path, build: Path, repository: str) -> None:
    base = _base_path(repository)
    audit_chapters(
        build / "data",
        build / "public",
        root / "site/current/data/forge/specification_chapters.yml",
        base_path=base,
    )
    audit_readers(build / "data", build / "public", base)


def _audit_links(build: Path, repository: str, subtree: str) -> None:
    errors = audit_links(build / "public", subtree, _base_path(repository))
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Rendered link audit passed: {subtree}")


def _require_page(path: Path, *markers: str) -> None:
    if not path.is_file():
        raise ValueError(f"Missing preview page: {path}")
    if markers:
        content = path.read_text(encoding="utf-8")
        for marker in markers:
            if marker not in content:
                raise ValueError(f"Missing preview marker {marker!r}: {path}")


def _project_lane(build: Path, projection: Path, lane: str) -> None:
    content = projection / "content"
    content.mkdir(parents=True)
    if lane == "main":
        for child in (build / "content").iterdir():
            if child.name in {"dev", "pr", "test", _CANDIDATE}:
                continue
            if child.is_dir():
                shutil.copytree(child, content / child.name)
            else:
                shutil.copy2(child, content / child.name)
    else:
        name = "dev" if lane == "dev" else "pr"
        shutil.copytree(build / "content" / name, content / name)
    if lane != "test":
        for name in (f"forge/modeling/{lane}.json", f"forge/developer/{lane}.json"):
            source = build / "data" / name
            if source.is_file():
                destination = projection / "data" / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)


def _base_path(repository: str) -> str:
    return f"/{repository.split('/', 1)[-1]}/"


if __name__ == "__main__":
    main()
