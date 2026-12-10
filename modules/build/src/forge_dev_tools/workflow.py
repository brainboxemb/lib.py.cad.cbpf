"""Translate qualification workflow inputs into the existing runner command."""

import os
import subprocess
import sys
from collections.abc import Mapping


def main() -> None:
    """Execute the selected qualification without changing its runner contract."""
    subprocess.run(
        [sys.executable, "-m", "forge_dev_tools", *qualification_args(os.environ)],
        check=True,
    )


def qualification_args(env: Mapping[str, str]) -> list[str]:
    """Resolve the action inputs without duplicating the runner's selection policy."""
    mode = env["RUN_MODE"]
    modes = {
        "auto-focus": ["--auto-focus"],
        "active-step": ["--active-step"],
        "focused": ["--focus"],
        "all-steps": ["--all-steps"],
        "qualification": [],
    }
    if mode not in modes:
        raise ValueError(f"Invalid qualification mode: {mode}")
    step, layer = env["SELECTED_STEP"], env["SELECTED_LAYER"]
    if (step or layer != "all") and mode != "focused":
        raise ValueError("Step/layer selection requires focused mode")
    args = ["--branch", env["SOURCE_BRANCH"], *modes[mode]]
    if step:
        args.extend(("--step", step))
    if layer != "all":
        args.extend(("--layer", layer))
    if env["RUN_STRATEGY"] != "default":
        args.extend(("--run-strategy", env["RUN_STRATEGY"]))
    return args


if __name__ == "__main__":
    main()
