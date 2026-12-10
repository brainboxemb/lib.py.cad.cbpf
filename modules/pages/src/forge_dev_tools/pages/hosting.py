"""Request a hosting refresh after successful Git publication."""

import os
import subprocess


def request_hosting_refresh(repository: str) -> None:
    """Request the optional Pages refresh without invalidating published trees."""
    try:
        subprocess.run(
            ["gh", "api", "--method", "POST", f"repos/{repository}/pages/builds"],
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        print("::warning::Hosting refresh unavailable. Git trees are published.")


def main() -> None:
    """Request the repository's Pages hosting refresh."""
    request_hosting_refresh(os.environ["GITHUB_REPOSITORY"])


if __name__ == "__main__":
    main()
