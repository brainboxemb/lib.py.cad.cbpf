"""Conservative event-based software qualification decision."""

import json
import os
import re
import subprocess
from pathlib import Path


def needs_build(event_name, event):
    """Build on manual requests, code changes or uncertain comparisons."""
    if event_name == "push":
        before, after = event.get("before"), event.get("after")
    elif event_name == "pull_request":
        pr = event["pull_request"]
        after = pr["head"]["sha"]
        # Draft feedback is incremental; ready PRs always assess the entire
        # proposed code change, including when the latest commit is docs-only.
        before = (
            event.get("before")
            if pr["draft"] and event["action"] == "synchronize"
            else pr["base"]["sha"]
        )
    else:
        return True
    if not all(
        isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha)
        and sha != "0" * 40 for sha in (before, after)
    ):
        return True
    try:
        for sha in (before, after):
            if subprocess.run(
                ["git", "cat-file", "-e", sha + "^{commit}"],
                capture_output=True, check=False,
            ).returncode:
                subprocess.run(
                    ["git", "fetch", "--no-tags", "--depth=1", "origin", sha],
                    check=True, capture_output=True,
                )
        changed = subprocess.check_output(
            ["git", "diff", "--no-renames", "--name-only", "-z", before, after]
        )
    except (OSError, subprocess.CalledProcessError):
        return True
    return any(not path.endswith(b".md") for path in changed.split(b"\0") if path)


def main():
    """Publish a decision without installing qualification tooling."""
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    software = needs_build(os.environ["GITHUB_EVENT_NAME"], event)
    print("Software qualification required" if software else
          "No software changes; qualification skipped")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"software={str(software).lower()}\n")


if __name__ == "__main__":
    main()
