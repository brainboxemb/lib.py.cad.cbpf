"""Run explicit historical maintenance using the selected source's own tools."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Execute one operation inside the selected historical source checkout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("select", "prepare", "qualify"))
    operation = parser.parse_args().operation
    root = Path.cwd()
    if operation == "select":
        matrix = select_matrix(root, os.environ["OPERATION"], os.environ["STEP"])
        print(matrix)
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            output.write(f"matrix={matrix}\n")
    elif operation == "prepare":
        prepare_checkout(root, os.environ["SOURCE"])
    else:
        success = qualify(
            root, os.environ["STEP"], os.environ["SOURCE"], os.environ["ARCHIVE"]
        )
        raise SystemExit(0 if success else 1)


def select_matrix(root: Path, operation: str, step: str) -> str:
    """Resolve the archive matrix with the selected checkout's own archive CLI."""
    if operation not in {"verify", "qualify", "publish"}:
        raise ValueError(f"Unknown maintenance operation: {operation}")
    roots = (
        (root / "modules/common/src", root / "modules/archive/src")
        if (root / "modules/archive").is_dir()
        else (root / "tools/src",)
    )
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(map(str, roots))}
    return subprocess.check_output(
        [
            sys.executable,
            "-m",
            "forge_dev_tools.archive",
            "select" if operation == "qualify" else "verify",
            "--step",
            step,
        ],
        cwd=root,
        env=env,
        text=True,
    ).strip()


def prepare_checkout(root: Path, source: str) -> None:
    """Install the exact selected source's dependencies, not current tooling."""
    _require_source(root, source)
    packages = (
        [
            "./modules/common",
            "./modules/verification",
            "./modules/documentation",
            "./modules/build",
            "./modules/archive",
            "./modules/pages",
        ]
        if (root / "modules/build").is_dir()
        else ["./tools"]
    )
    subprocess.run(
        [sys.executable, "-m", "pip", "install", *packages], cwd=root, check=True
    )


def qualify(root: Path, step: str, source: str, archive: str) -> bool:
    """Requalify an immutable source using its own selected runner and layers."""
    _require_source(root, source)
    # This entry point runs as a standalone file after installation of the
    # historical checkout. These imports deliberately resolve that version.
    import yaml

    from forge_dev_tools.runner import run
    from forge_dev_tools.selection import RunSelection

    layers = yaml.safe_load((root / "ci.yml").read_text())["steps"][step]
    selection = RunSelection(
        {step: layers}, "continue-on-error", "maintenance", "qualification", "selected"
    )
    success = run(root, selection, source, "archive/steps")
    (root / "build/archive-provenance.json").write_text(
        json.dumps(
            {
                "step": step,
                "archive": archive,
                "source": source,
                "purpose": "new historical requalification, not original acceptance",
            },
            indent=2,
        )
    )
    return success


def _require_source(root: Path, source: str) -> None:
    actual = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    if actual != source:
        raise ValueError("Historical checkout differs from the selected source")


if __name__ == "__main__":
    main()
