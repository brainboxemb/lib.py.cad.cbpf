"""Shared validation for branch-owned build requests."""

import os
import re
import subprocess
from pathlib import Path
from typing import Any

import yaml


def read_build_request(
    root: Path, branch: str, *, allow_modules: bool = False
) -> dict[str, Any]:
    """Read the explicit branch-owned request; validate its shape once."""
    data = yaml.safe_load((root / "build.yml").read_text(encoding="utf-8"))
    required = {"schema", "branch", "steps", "layers"}
    optional = {"run_strategy", "model_collections", "risk_reason", "library_tests"}
    if allow_modules:
        required = {"schema", "branch"}
        optional |= {"steps", "layers", "modules", "pages_preview"}
    if not isinstance(data, dict) or not required <= set(data) <= required | optional:
        raise ValueError("Unknown or missing override keys")
    if data["schema"] != 1 or data["branch"] != branch:
        raise ValueError("Override schema or branch mismatch")
    if allow_modules:
        if ("steps" in data) != ("layers" in data):
            raise ValueError("Product selection requires both steps and layers")
        validate_module_request(data.get("modules", []))
        if type(data.get("pages_preview", False)) is not bool:
            raise ValueError("pages_preview must be a boolean")
        if "steps" not in data:
            if not data.get("modules"):
                raise ValueError("Empty build request")
            if {"library_tests", "model_collections", "risk_reason"} & set(data):
                raise ValueError("Product test selectors require product layers")
    return data


def validate_module_request(value: object) -> None:
    """Validate the module selection syntax without loading repository metadata."""
    if isinstance(value, str) and value in {"all", "auto"}:
        return
    if (
        not isinstance(value, list)
        or any(
            not isinstance(name, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", name)
            for name in value
        )
        or len(set(value)) != len(value)
    ):
        raise ValueError("Invalid module request")


def read_module_policy(config: dict[str, Any], mode: str) -> dict[str, Any]:
    """Validate the mandatory module policy from the already loaded CI config."""
    policy = config.get("modules")
    if (
        not isinstance(policy, dict)
        or set(policy) != {"draft", "ready", "permanent", "static"}
        or policy["draft"] != "auto"
        or not isinstance(policy["static"], list)
    ):
        raise ValueError("Invalid CI module policy")
    validate_module_request(policy["static"])
    for name in ("ready", "permanent"):
        row = policy[name]
        if (
            not isinstance(row, dict)
            or set(row) != {"required", "affected"}
            or not isinstance(row["required"], list)
            or type(row["affected"]) is not bool
        ):
            raise ValueError(f"Invalid CI module policy: {name}")
        validate_module_request(row["required"])
    if mode == "draft":
        return {"required": [], "affected": True, "static": policy["static"]}
    if mode not in {"ready", "permanent"}:
        raise ValueError("Unknown CI module policy mode")
    return {**policy[mode], "static": policy["static"]}


def inherited_override(root: Path, override: Path, branch: str) -> bool:
    """Ignore only a different owner's byte-identical verified base request."""
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
        return False
    try:
        current = override.read_bytes()
        data = yaml.safe_load(current)
        if not isinstance(data, dict):
            return False
        owner = data.get("branch")
        if not isinstance(owner, str) or not owner.strip() or owner == branch:
            return False
        parents = subprocess.check_output(
            ["git", "rev-list", "--parents", "-n1", "HEAD"], cwd=root, text=True
        ).split()
        if len(parents) != 3 or not re.fullmatch(r"[0-9a-f]{40}", parents[1]):
            return False
        before = subprocess.check_output(
            ["git", "show", f"{parents[1]}:build.yml"], cwd=root
        )
        return before == current
    except (OSError, subprocess.CalledProcessError, yaml.YAMLError):
        return False
