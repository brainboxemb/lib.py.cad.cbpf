"""Measure published site capacity and request an optional hosting refresh."""

import json
import os
import re
import subprocess

_HEADROOM_BYTES = 900_000_000
_SITE_LIMIT_BYTES = 1_000_000_000


def request_hosting_refresh(repository: str) -> None:
    """Request a refresh only for a complete, supported-size published tree."""
    try:
        inventory = subprocess.check_output(
            ["gh", "api", f"repos/{repository}/git/trees/gh-pages?recursive=1"],
            text=True,
        )
        size, count, lanes = _measure_tree(json.loads(inventory))
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print(
            f"::warning::Hosting capacity unavailable: {error}. "
            "Git trees are published; refresh not requested."
        )
        return

    print(f"Pages tree: {size:,} bytes in {count:,} files.")
    for lane, lane_size in lanes.items():
        print(f"  {lane}: {lane_size:,} bytes")
    if size > _SITE_LIMIT_BYTES:
        print(
            "::warning::Published site exceeds the 1 GB hosting limit. "
            "Git trees are published; refresh not requested."
        )
        return
    if size > _HEADROOM_BYTES:
        print("::warning::Published site exceeds the 900 MB capacity target.")
    try:
        subprocess.run(
            ["gh", "api", "--method", "POST", f"repos/{repository}/pages/builds"],
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        print("::warning::Hosting refresh unavailable. Git trees are published.")
    else:
        print("Hosting refresh requested; deployment success is not verified.")


def main() -> None:
    """Request the repository's Pages hosting refresh."""
    request_hosting_refresh(os.environ["GITHUB_REPOSITORY"])


def _measure_tree(inventory: object) -> tuple[int, int, dict[str, int]]:
    """Count complete Git tree paths, including repeated blob identities."""
    if (
        not isinstance(inventory, dict)
        or inventory.get("truncated") is not False
        or not isinstance(inventory.get("tree"), list)
        or not isinstance(inventory.get("sha"), str)
        or not re.fullmatch(r"[a-f0-9]{40}", inventory["sha"])
    ):
        raise ValueError("Incomplete Pages tree inventory")
    lanes = dict.fromkeys(("main", "main history", "dev", "dev history", "test"), 0)
    seen: set[str] = set()
    count = 0
    for entry in inventory["tree"]:
        if not isinstance(entry, dict):
            raise ValueError("Invalid Pages tree entry")
        path = entry.get("path")
        if (
            not isinstance(path, str)
            or any(part in {"", ".", ".."} for part in path.split("/"))
            or path in seen
        ):
            raise ValueError("Invalid or duplicate Pages tree path")
        seen.add(path)
        if entry.get("type") == "tree" and entry.get("mode") == "040000":
            continue
        size = entry.get("size")
        if (
            entry.get("type") != "blob"
            or entry.get("mode") not in {"100644", "100755"}
            or type(size) is not int
            or size < 0
        ):
            raise ValueError("Invalid Pages file size or type")
        if path.startswith(("dev/history/", "dev/steps/")):
            lane = "dev history"
        elif path.startswith(("history/", "steps/")):
            lane = "main history"
        elif path.startswith("dev/"):
            lane = "dev"
        elif path.startswith(("test/", "pr/")):
            lane = "test"
        else:
            lane = "main"
        lanes[lane] += size
        count += 1
    if "index.html" not in seen or count == 0:
        raise ValueError("Missing Pages landing page")
    print(f"Measured Pages tree: {inventory['sha']}")
    return sum(lanes.values()), count, lanes


if __name__ == "__main__":
    main()
