"""Classify software changes from verified Git comparisons."""

import json
import os
import subprocess
from pathlib import Path
from typing import Any

from forge_dev_tools import change_paths


def main() -> None:
    """Publish a decision without installing qualification tooling."""
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    software = needs_build(
        os.environ["GITHUB_EVENT_NAME"],
        event,
        integration_source=os.environ.get("INTEGRATION_SOURCE", ""),
    )
    print(
        "Software qualification required"
        if software
        else "No software changes; qualification skipped"
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"software={str(software).lower()}\n")


def needs_build(
    event_name: str, event: dict[str, Any], *, integration_source: str = ""
) -> bool:
    """Qualify software changes and manual requests, not unverified PRs."""
    root = Path.cwd()
    if integration_source:
        if (
            event_name != "workflow_dispatch"
            or event.get("inputs", {}).get("mode") != "qualification"
            or os.environ.get("GITHUB_REF_NAME") not in {"main", "dev"}
            or not change_paths._valid_sha(integration_source)
        ):
            raise ValueError("Integration comparison requires an exact permanent source")
        parents = subprocess.check_output(
            ["git", "rev-list", "--parents", "-n1", "HEAD"], cwd=root, text=True
        ).split()
        if len(parents) < 2 or parents[0] != integration_source:
            raise ValueError("Integration checkout differs from the accepted source")
        paths = change_paths._diff_paths(root, parents[1], integration_source)
    elif event_name == "pull_request":
        paths = change_paths.changed_paths(root, event, incremental=True)
    elif event_name == "push":
        before, after = event.get("before"), event.get("after")
        if not (change_paths._valid_sha(before) and change_paths._valid_sha(after)):
            return True
        try:
            paths = change_paths._diff_paths(root, before, after)
        except (OSError, subprocess.CalledProcessError):
            return True
    else:
        return True
    return any(not path.endswith(".md") for path in paths)


if __name__ == "__main__":
    main()
