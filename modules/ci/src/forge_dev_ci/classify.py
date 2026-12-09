"""Classify software changes from verified Git comparisons."""

import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any, TypeGuard


def main() -> None:
    """Publish a decision without installing qualification tooling."""
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    software = needs_build(os.environ["GITHUB_EVENT_NAME"], event)
    print(
        "Software qualification required"
        if software
        else "No software changes; qualification skipped"
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"software={str(software).lower()}\n")


def needs_build(event_name: str, event: dict[str, Any]) -> bool:
    """Qualify software changes and manual requests, not unverified PRs."""
    root = Path.cwd()
    if event_name == "pull_request":
        paths = changed_paths(root, event, incremental=True)
    elif event_name == "push":
        before, after = event.get("before"), event.get("after")
        if not (_valid_sha(before) and _valid_sha(after)):
            return True
        try:
            paths = _diff_paths(root, before, after)
        except (OSError, subprocess.CalledProcessError):
            return True
    else:
        return True
    return any(not path.endswith(".md") for path in paths)


def changed_paths(
    root: Path, event: dict[str, Any], *, incremental: bool = False
) -> tuple[str, ...]:
    """Compare the verified PR checkout; optionally use draft head changes."""
    try:
        pr = event["pull_request"]
        base, head = pr["base"]["sha"], pr["head"]["sha"]
    except (KeyError, TypeError) as error:
        raise ValueError("Missing PR base/head metadata") from error
    if not (_valid_sha(base) and _valid_sha(head)):
        raise ValueError("Invalid PR base/head revision")
    try:
        parents = subprocess.check_output(
            ["git", "rev-list", "--parents", "-n1", "HEAD"], cwd=root, text=True
        ).split()
    except (OSError, subprocess.CalledProcessError) as error:
        raise ValueError("Cannot inspect the PR checkout") from error
    if len(parents) != 3 or parents[1:] != [base, head]:
        raise ValueError(
            "PR checkout parents differ from event base/head; synchronize the PR and retry"
        )
    # Draft feedback can use a smaller verified comparison. Ready and module
    # selection always assess the entire proposed change, not the last commit.
    if incremental and pr.get("draft") and event.get("action") == "synchronize":
        before = event.get("before")
        if _valid_sha(before):
            try:
                return _diff_paths(root, before, head)
            except (OSError, subprocess.CalledProcessError):
                pass
        print("Previous draft revision unavailable; using verified complete PR diff")
    try:
        return _diff_paths(root, base, parents[0])
    except (OSError, subprocess.CalledProcessError) as error:
        raise ValueError(
            "Cannot compare verified PR revisions; synchronize and retry"
        ) from error


def _valid_sha(value: object) -> TypeGuard[str]:
    return (
        isinstance(value, str)
        and re.fullmatch(r"[0-9a-f]{40}", value) is not None
        and value != "0" * 40
    )


def _diff_paths(root: Path, before: str, after: str) -> tuple[str, ...]:
    for sha in (before, after):
        if subprocess.run(
            ["git", "cat-file", "-e", sha + "^{commit}"],
            cwd=root,
            capture_output=True,
            check=False,
        ).returncode:
            subprocess.run(
                ["git", "fetch", "--no-tags", "--depth=1", "origin", sha],
                cwd=root,
                check=True,
                capture_output=True,
            )
    changed = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-only", "-z", before, after],
        cwd=root,
    )
    return tuple(os.fsdecode(path) for path in changed.split(b"\0") if path)
