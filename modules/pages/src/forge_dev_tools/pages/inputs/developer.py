"""Read retained developer evidence and guidance from selected lane inputs."""

import json
from pathlib import Path
from typing import Any

from forge_dev_tools.agent_bundle import guide_records
from forge_dev_tools.pages.git_source import GitSource, blob_link
from forge_dev_tools.pages.inputs.qualification import LaneInputs
from forge_dev_tools.published_evidence import published_baseline


def read_developer_data(
    source: GitSource, repository_url: str, inputs: LaneInputs
) -> dict[str, Any] | None:
    """Read the retained bundle and current authored guidance without rendering."""
    head, build = inputs.head, inputs.build
    source_files, evidence = inputs.source_files, inputs.evidence
    if not build or "agent/developer-data.json" not in evidence:
        return None
    developer = json.loads(source.read(build, "agent/developer-data.json"))
    bundle = json.loads(source.read(build, "agent/manifest.json"))
    if (
        developer.get("source_sha") != bundle.get("source_sha")
        or len(developer["topics"]) != bundle.get("topics")
        or len(developer["tests"]) != bundle.get("declared_tests")
    ):
        raise ValueError("Developer bundle identity differs")
    baseline, _ = published_baseline(
        evidence,
        lambda path: source.read(build, path),
        developer["source_sha"],
    )
    if baseline["status"] == "available":
        developer["accepted_baseline"] = {
            **baseline,
            "manifest_link": blob_link(repository_url, build, baseline["manifest"]),
            "verification_link": blob_link(repository_url, build, baseline["verification"]),
        }
        if "agent/evidence/index.json" in evidence:
            published = json.loads(source.read(build, "agent/evidence/index.json"))
            if all(
                published.get(key) == value for key, value in baseline.items()
            ):
                developer["accepted_baseline"]["index_link"] = blob_link(
                    repository_url, build, "agent/evidence/index.json"
                )
    if head:
        # The authored guidance is current source, not observed test data.
        # A Markdown-only change must not require a new CAD build.
        directories = {
            parent.as_posix()
            for path in source_files
            for parent in Path(path).parents
        }

        def path_kind(path: str) -> str | None:
            if path in source_files:
                return "blob"
            return "tree" if path in directories else None

        guides = guide_records(
            f"{repository_url}/{head}",
            lambda path: source.read(head, path),
            path_kind,
        )
        if guides:
            developer["guides"] = guides
            developer["guidance_source_sha"] = head
    return developer
