"""Resolve an active root or an explicitly checked-out legacy snapshot."""

import re
import subprocess
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml


def documentation_root(step: Path) -> Path:
    """Resolve controlled sources, preserving the original historical layout."""
    docs = step / "docs"
    dhf = docs / "dhf"
    if dhf.is_dir():
        legacy = ("requirements.md", "specifications", "verification", "history")
        if any((docs / path).exists() for path in legacy):
            raise ValueError("Mixed DHF and legacy documentation sources")
        return dhf
    return docs


def test_config_path(step: Path, name: str) -> Path:
    """Resolve test-owned inputs without changing historical snapshot paths."""
    current = step / "tests" / name
    legacy = step / name
    if legacy.is_file():
        if current.exists():
            raise ValueError(f"Mixed current and historical test configuration: {name}")
        return legacy
    return current


def runtime_config(step: Path) -> dict[str, dict[str, Any]]:
    """Read the SCPF runtime mapping or normalize an immutable older layout."""
    legacy_path = step / "runtime.yml"
    ci = step / "ci.yml"
    if ci.is_file():
        data = yaml.safe_load(ci.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "runtimes" in data:
            if legacy_path.exists():
                raise ValueError("Mixed central and legacy runtime configuration")
            runtimes = data["runtimes"]
            if (
                data.get("schema") != 1
                or not isinstance(runtimes, dict)
                or "solidcraft" not in runtimes
                or not all(isinstance(pin, dict) for pin in runtimes.values())
            ):
                raise ValueError("Invalid runtime mapping in ci.yml")
            solidcraft = runtimes["solidcraft"]
            if not all(
                isinstance(solidcraft.get(key), str) and solidcraft[key]
                for key in ("image", "version")
            ):
                raise ValueError("Missing SolidCraft runtime image or version")
            if "digest" in solidcraft:
                digest = solidcraft["digest"]
                repository = solidcraft["image"].rsplit(":", 1)[0]
                if not isinstance(digest, str) or not re.fullmatch(
                    re.escape(repository) + r"@sha256:[0-9a-f]{64}", digest
                ):
                    raise ValueError("Invalid SolidCraft runtime digest")
            return runtimes
    legacy = yaml.safe_load(legacy_path.read_text(encoding="utf-8"))
    if not isinstance(legacy, dict):
        raise ValueError("Invalid historical runtime configuration")
    result = {
        "solidcraft": {
            "image": legacy.get("image"),
            "version": legacy.get("solidcraft_version"),
            "allowed_paths": legacy.get("solidcraft_allowed_paths", []),
            "path_policy": legacy.get("solidcraft_path_policy", "connector-env"),
        }
    }
    if "mitcad" in legacy:
        result["mitcad"] = legacy["mitcad"]
    return result


def runtime_digest_matches(
    expected: Mapping[str, Any], observed: Mapping[str, Any]
) -> bool:
    """Check a configured digest; historical configurations may omit it."""
    if "digest" not in expected:
        return True
    digests = observed.get("repo_digests")
    return isinstance(digests, list) and expected["digest"] in digests


def active_step_from_config(content: str) -> str:
    """Read the single active-root milestone from the existing CI contract."""
    config = yaml.safe_load(content)
    if not isinstance(config, dict) or config.get("schema") != 1:
        raise ValueError("Invalid active CI configuration")
    name = _validate_step(config.get("active_step"))
    steps = config.get("steps")
    if not isinstance(steps, dict) or set(steps) != {name}:
        raise ValueError("Active-root CI must select exactly its milestone")
    return name


def _validate_step(name: object) -> str:
    if not isinstance(name, str) or not re.fullmatch(r"step[0-9]{4}", name):
        raise ValueError(f"Invalid active step: {name!r}")
    return name


def active_step_name(root: Path) -> str | None:
    """Recognize the current root or the historical root marker."""
    marker = root / "step.txt"
    if marker.is_file():
        return _validate_step(marker.read_text(encoding="utf-8").strip())
    config = root / "ci.yml"
    if (root / "pyproject.toml").is_file() and config.is_file():
        return active_step_from_config(config.read_text(encoding="utf-8"))
    return None


def revision_step(root: Path, revision: str) -> str | None:
    """Read the milestone of an exact Git revision without a checkout."""

    def read(path: str) -> str:
        return subprocess.check_output(
            ["git", "show", f"{revision}:{path}"], cwd=root, text=True
        )

    files = set(
        subprocess.check_output(
            ["git", "ls-tree", "--name-only", revision], cwd=root, text=True
        ).splitlines()
    )
    if "step.txt" in files:
        return _validate_step(read("step.txt").strip())
    if {"ci.yml", "pyproject.toml"} <= files:
        return active_step_from_config(read("ci.yml"))
    return None


def step_name(step: Path) -> str:
    """Return the milestone ID independently of its checkout directory."""
    return active_step_name(step) or step.name


def discover_steps(root: Path) -> dict[str, Path]:
    """Discover one active package, or the legacy historical layout."""
    legacy = {
        path.name: path
        for path in sorted(root.iterdir())
        if re.fullmatch(r"step[0-9]{4}", path.name)
        and (path / "pyproject.toml").is_file()
    }
    active = active_step_name(root)
    if active is None:
        return legacy
    if legacy:
        raise ValueError("Mixed active and legacy step directories")
    if not (root / "pyproject.toml").is_file():
        raise ValueError("Active package has no pyproject.toml")
    return {active: root}


def step_path(root: Path, name: str) -> Path:
    """Resolve the selected source without substituting a historical snapshot."""
    try:
        return discover_steps(root)[name]
    except KeyError as error:
        raise ValueError(f"Unavailable source step: {name}") from error


def package_name(step: Path) -> str:
    """Resolve the current package or the immutable historical namespace."""
    current = (step / "src/cbpf").is_dir()
    legacy = (step / "src/forge").is_dir()
    if current and legacy:
        raise ValueError("Mixed CBPF and historical Forge packages")
    return "cbpf" if current else "forge"
