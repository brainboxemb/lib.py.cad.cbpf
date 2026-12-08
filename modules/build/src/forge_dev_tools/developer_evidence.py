"""Shared checkout and output boundaries for exploratory developer actions."""

import hashlib
import subprocess
from pathlib import Path

from forge_dev_tools.layout import active_step_name


def require_root(root: Path) -> None:
    """Require the active Git checkout and product package root."""
    if Path(_git(root, "rev-parse", "--show-toplevel")).resolve() != root.resolve():
        raise ValueError("Use the active source checkout root")
    if active_step_name(root) is None or not (root / "src/cbpf").is_dir():
        raise ValueError("Expected the active Forge product root")


def validate_output(root: Path, output: Path) -> None:
    """Keep new exploratory output separate from qualification evidence."""
    root, output = root.resolve(), output.resolve()
    if output.exists():
        raise ValueError("Developer output must not already exist")
    if output.is_relative_to(root) and not output.is_relative_to(
        root / "build/developer"
    ):
        raise ValueError("Use build/developer/ or an external evidence directory")


def source_identity(root: Path) -> dict[str, str]:
    """Record tracked diff and status; not a full hash of arbitrary imports."""
    return {
        "sha": _git(root, "rev-parse", "HEAD"),
        "status": _git(root, "status", "--porcelain"),
        "diff": hashlib.sha256(
            subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=root)
        ).hexdigest(),
    }


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
