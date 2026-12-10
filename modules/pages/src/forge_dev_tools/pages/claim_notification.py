"""Validate a completed claim notification before loading the publisher."""

import json
import os
import re
import subprocess
from pathlib import Path


def main() -> None:
    """Suppress reconciliation when the notified job did not actually succeed."""
    if not notification_succeeded(
        os.environ["GITHUB_REPOSITORY"], os.environ["RUN_ID"], os.environ["ATTEMPT"]
    ):
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            output.write("reconcile=false\n")


def notification_succeeded(repository: str, run_id: str, attempt: str) -> bool:
    """Require a successful notify job from the exact run attempt, on any page."""
    if not all(re.fullmatch(r"[0-9]+", value) for value in (run_id, attempt)):
        raise ValueError("Invalid notification run identity")
    pages = json.loads(
        subprocess.check_output(
            [
                "gh",
                "api",
                "--paginate",
                "--slurp",
                f"repos/{repository}/actions/runs/{run_id}/attempts/{attempt}/jobs",
            ],
            text=True,
        )
    )
    return any(
        job["name"] == "notify" and job["conclusion"] == "success"
        for page in pages
        for job in page["jobs"]
    )


if __name__ == "__main__":
    main()
