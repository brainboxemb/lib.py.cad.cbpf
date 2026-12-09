"""Reproduce the developer's expected CLI failure without masking other exits."""

import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Run the explicit impossible-shell diagnostic."""
    reproduce_impossible_shell(Path.cwd())


def reproduce_impossible_shell(root: Path) -> None:
    """Require the documented model probe to exit with exactly status one."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "forge_dev_tools.model_probe",
            "modules/build/tests/fixtures/probe_impossible_shell.py",
            "--out",
            "build/developer/impossible-shell",
            "--native",
        ],
        cwd=root,
        check=False,
    )
    if result.returncode != 1:
        raise RuntimeError(
            f"Expected impossible-shell exit 1, got {result.returncode}"
        )


if __name__ == "__main__":
    main()
