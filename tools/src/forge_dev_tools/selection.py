"""Validate and select independent step qualification."""

from pathlib import Path

import yaml


def select(root: Path, branch: str, focus: bool) -> dict[str, list[str]]:
    """Read the repository contract and validate any work-branch override."""
    config = yaml.safe_load((root / "ci.yml").read_text(encoding="utf-8"))
    if config["schema"] != 1:
        raise ValueError("Unsupported CI schema")
    steps = config["steps"]
    if not isinstance(steps, dict) or not steps:
        raise ValueError("No configured steps")
    for step, layers in steps.items():
        if not (root / step / "cadlib/pyproject.toml").is_file():
            raise ValueError(f"Unknown step owner: {step}")
        _validate(layers, ["static", "unit", "integration", "docs"])
    override = root / "build.yml"
    if branch in {"main", "dev"} or not override.exists():
        return steps
    data = yaml.safe_load(override.read_text(encoding="utf-8"))
    if set(data) != {"schema", "branch", "steps", "layers"}:
        raise ValueError("Unknown or missing override keys")
    if data["schema"] != 1 or data["branch"] != branch:
        raise ValueError("Override schema or branch mismatch")
    _validate(data["steps"], list(steps))
    for step in data["steps"]:
        _validate(data["layers"], steps[step])
    if focus:
        return {step: data["layers"] for step in data["steps"]}
    return steps


def _validate(values: list[str], allowed: list[str]) -> None:
    if (
        not isinstance(values, list)
        or not values
        or any(not isinstance(value, str) or value not in allowed for value in values)
        or len(set(values)) != len(values)
    ):
        raise ValueError(f"Invalid selection: {values!r}")
