"""Orchestrate independent Pages lanes without changing publication authority."""

import argparse
import json
import os
import re
from pathlib import Path


def main() -> None:
    """Execute one lane operation in the workflow's selected checkout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "operation", choices=("generate", "publish-documents", "render", "publish")
    )
    operation = parser.parse_args().operation
    root = Path.cwd()
    repository = os.environ["GITHUB_REPOSITORY"]
    lane = os.environ["LANE"]
    current_only = os.environ.get("CURRENT_ONLY") == "true"
    if operation == "generate":
        generate_documents(root, repository, lane, current_only=current_only)
    elif operation == "publish-documents":
        publish_documents(
            root,
            repository,
            lane,
            Path(os.environ["RUNNER_TEMP"]) / "lane-documents",
            Path(os.environ["GITHUB_OUTPUT"]),
            current_only=current_only,
        )
    elif operation == "render":
        render_documents(
            root,
            repository,
            lane,
            Path(os.environ["GITHUB_OUTPUT"]),
            doc_sha=os.environ.get("DOC_SHA") or None,
            current_only=current_only,
        )
    else:
        publish_site(
            root,
            Path(os.environ["RUNNER_TEMP"]) / "lane-site",
            lane,
            os.environ["EXPECTED_REFS"],
            os.environ["RENDER_SCOPE"],
            current_only=current_only,
        )


def generate_documents(
    root: Path, repository: str, lane: str, *, current_only: bool
) -> None:
    """Prepare and generate a read-only projection of the selected source."""
    from forge_dev_tools.pages.doc_projection import project_lane
    from forge_dev_tools.pages.git_source import GitSource
    from forge_dev_tools.pages.prepare_checkout import prepare_checkout

    prepare_checkout(root.resolve(), lane=lane, current_only=current_only)
    project_lane(
        GitSource(root),
        repository,
        lane,
        root / "build/projection",
        independent=True,
        current_only=current_only,
    )


def publish_documents(
    root: Path,
    repository: str,
    lane: str,
    projection: Path,
    output: Path,
    *,
    current_only: bool,
) -> None:
    """Accept the projection and return validated identities to the workflow."""
    from forge_dev_tools.pages.publication.documents import accept_projection

    source, document = accept_projection(
        root, repository, lane, projection, current_only=current_only
    )
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (source, document)):
        raise ValueError("Invalid published documentation identity")
    _write_outputs(output, source_sha=source, doc_sha=document)


def render_documents(
    root: Path,
    repository: str,
    lane: str,
    output: Path,
    *,
    doc_sha: str | None,
    current_only: bool,
) -> None:
    """Render a single projection and record its exact publication inputs."""
    from forge_dev_tools.pages.doc_compose import compose_lane
    from forge_dev_tools.pages.site_build import render_lane

    projection = root / "build/projection"
    refs = compose_lane(
        root, repository, lane, projection, doc_sha=doc_sha, current_only=current_only
    )
    render_lane(
        (root / "site").resolve(),
        projection.resolve(),
        (root / "build/lane").resolve(),
        lane,
        current_only=current_only,
    )
    _write_outputs(
        output,
        scope="current" if current_only else "full",
        **{"expected-refs": json.dumps(refs, sort_keys=True)},
    )


def publish_site(
    root: Path,
    site: Path,
    lane: str,
    expected_refs: str,
    scope: str,
    *,
    current_only: bool,
) -> None:
    """Reject inconsistent render scope before invoking the atomic publisher."""
    # The static publisher needs only the common and Pages source modules.
    from forge_dev_tools.pages.publish import publish_lane

    if not expected_refs:
        raise ValueError("Missing expected publication refs")
    if scope == "current":
        if lane not in {"main", "dev"} or not current_only:
            raise ValueError("Invalid current publication scope")
        if any((site / route).exists() for route in ("history", "steps")):
            raise ValueError("Current output overlaps history routes")
    elif scope == "full":
        if current_only:
            raise ValueError("Full publication conflicts with current scope")
        if lane != "test" and not all(
            (site / route / "index.html").is_file() for route in ("history", "steps")
        ):
            raise ValueError("Missing full publication history routes")
    else:
        raise ValueError("Missing or invalid render scope")
    refs = json.loads(expected_refs)
    publish_lane(root, site, lane, refs, current_only=scope == "current")


def _write_outputs(output: Path, **values: str) -> None:
    with output.open("a", encoding="utf-8") as stream:
        for name, value in values.items():
            stream.write(f"{name}={value}\n")


if __name__ == "__main__":
    main()
