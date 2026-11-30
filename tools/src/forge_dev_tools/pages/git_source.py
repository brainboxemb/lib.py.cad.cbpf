"""Read immutable Git snapshots without checking out or executing them."""

import subprocess
from pathlib import Path


class GitSource:
    """Expose source and evidence files at resolved Git revisions."""

    def __init__(self, root: Path) -> None:
        """Set the repository root."""
        self._root = root

    def revision(self, ref: str) -> str | None:
        """Resolve a ref, or report its absence."""
        result = subprocess.run(
            ["git", "rev-parse", "--verify", f"{ref}^{{commit}}"],
            cwd=self._root,
            capture_output=True,
            text=True,
            check=False,
        )
        return result.stdout.strip() if result.returncode == 0 else None

    def files(self, revision: str) -> list[str]:
        """List paths belonging to a resolved revision."""
        return subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", revision],
            cwd=self._root,
            text=True,
        ).splitlines()

    def read(self, revision: str, path: str) -> str:
        """Read a text file from the exact revision."""
        return subprocess.check_output(
            ["git", "show", f"{revision}:{path}"],
            cwd=self._root,
            text=True,
            encoding="utf-8",
        )
