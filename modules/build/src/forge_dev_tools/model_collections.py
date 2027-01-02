"""Conservative exploratory model collection selection and evidence."""

import json
import os
import subprocess
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
import yaml

from forge_dev_tools.layout import step_name
from forge_dev_tools.qualification_scope import load_scope, scoped_modules
from forge_dev_tools.test_layout import layered, native_modules, native_roots


@dataclass(frozen=True)
class ModelPlan:
    """A requested selection with an independently evaluated risk decision."""

    requested: tuple[str, ...] = ()
    effective: tuple[str, ...] = ()
    reason: str = "Complete backend qualification"
    escalation: str = ""
    feedback_only: bool = False


def plan_models(
    root: Path,
    step: Path,
    requested: tuple[str, ...],
    reason: str,
    *,
    feedback_only: bool = False,
) -> ModelPlan:
    """Resolve conservative scope or explicit draft-only targeted feedback."""
    if not requested:
        return ModelPlan()
    groups, dependencies = load_config(step)
    if not set(requested) <= set(groups):
        raise ValueError("Unknown requested model collection")
    if step == root:
        # Active-root changes have no adjacent snapshot directory to compare.
        # Only explicit exploratory feedback can select fewer native tests.
        risk = "No adjacent snapshot comparison in the active root"
        if not feedback_only:
            return ModelPlan(requested, (), reason, risk)
        required = {"core", *requested}
        if "primary-smoke" in groups:
            required.add("primary-smoke")
        return ModelPlan(
            requested,
            tuple(sorted(required)),
            reason,
            f"Full primary qualification required: {risk}",
            True,
        )
    previous = root / f"step{int(step_name(step)[4:]) - 1:04d}"
    risk = ""
    if not previous.is_dir() or not _isolated_pr(root, step):
        risk = "Unproven isolated snapshot change"
    elif (
        not (previous / "runtime.yml").is_file() or not (step / "runtime.yml").is_file()
    ):
        risk = "Runtime pin is unavailable"
    elif (previous / "runtime.yml").read_bytes() != (step / "runtime.yml").read_bytes():
        risk = "Runtime pin changed"
    elif not _same_build_config(previous, step):
        risk = "Build configuration changed"
    if risk and not feedback_only:
        return ModelPlan(requested, (), reason, risk)
    required = {"core", *requested}
    if "primary-smoke" in groups:
        required.add("primary-smoke")
    for path in _changed_paths(previous, step) if previous.is_dir() else ():
        if _shared(path) or path not in dependencies:
            risk = risk or f"Broad or unmapped change: {path}"
            if not feedback_only:
                return ModelPlan(requested, (), reason, risk)
        required.update(dependencies.get(path, []))
        if path.startswith("tests/"):
            required.update(
                name for name, files in groups.items() if Path(path).name in files
            )
    if not required <= set(groups):
        raise ValueError("Missing required model collection")
    if feedback_only and risk:
        risk = f"Full primary qualification required: {risk}"
    return ModelPlan(requested, tuple(sorted(required)), reason, risk, feedback_only)


def load_config(
    step: Path,
) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """Validate collection membership and exact source dependency declarations."""
    raw = yaml.safe_load((step / "model-collections.yml").read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or set(raw) != {
        "schema",
        "collections",
        "dependencies",
    }:
        raise ValueError("Invalid model collection schema")
    groups, dependencies = raw["collections"], raw["dependencies"]
    if raw["schema"] != 1 or not isinstance(groups, dict) or "core" not in groups:
        raise ValueError("Invalid model collection schema")
    modules = native_modules(step)
    for name, files in groups.items():
        if (
            not isinstance(name, str)
            or not name
            or not isinstance(files, list)
            or not files
            or any(
                not isinstance(file, str)
                or Path(file).name != file
                or not file.startswith("test_")
                or not file.endswith(".py")
                or file not in modules
                for file in files
            )
            or len(set(files)) != len(files)
        ):
            raise ValueError(f"Invalid model collection: {name!r}")
    if not isinstance(dependencies, dict):
        raise ValueError("Invalid model collection dependencies")
    for path, names in dependencies.items():
        if (
            not isinstance(path, str)
            or not path.startswith(
                ("src/", "tests/backend/", "tests/integration/", "tests/native_legacy/")
            )
            or ".." in Path(path).parts
            or not isinstance(names, list)
            or not names
            or any(not isinstance(name, str) or name not in groups for name in names)
        ):
            raise ValueError(f"Invalid collection dependency: {path!r}")
    return groups, dependencies


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    """Filter only an explicit exploratory backend run and retain every node ID."""
    raw = os.environ.get("FORGE_MODEL_PLAN")
    if not raw:
        return
    plan = json.loads(raw)
    step = Path(os.environ["FORGE_STEP"])
    report = Path(os.environ["FORGE_EVIDENCE"]) / "tests/model-selection.json"
    all_ids = [item.nodeid for item in items]
    selected = list(items)
    omitted: list[pytest.Item] = []
    scope = os.environ.get("FORGE_NATIVE_SCOPE", "legacy")
    inventory = load_scope(step)
    if scope != "legacy" and inventory is None:
        raise pytest.UsageError("Native scope requires qualification.yml")
    if inventory is not None and scope != "legacy":
        actual = {item.path.name for item in items}
        declared: set[str] = set().union(*inventory.values())
        if actual != declared:
            raise pytest.UsageError(
                f"Incomplete native collection: {actual ^ declared}"
            )
    if plan.get("selection_kind") == "paths":
        if scope != "primary" or inventory is None or not plan["feedback_only"]:
            raise pytest.UsageError(
                "Library test paths require primary exploratory scope"
            )
        root = (step / "tests").resolve()
        allowed = set(plan["effective"])
        selected = [
            item
            for item in items
            if item.path.resolve().relative_to(root).as_posix() in allowed
        ]
        actual = {item.path.resolve().relative_to(root).as_posix() for item in selected}
        if (
            not allowed
            or actual != allowed
            or any(item.path.name not in inventory["primary"] for item in selected)
        ):
            raise pytest.UsageError(
                f"Incomplete library test selection: {allowed ^ actual}"
            )
        stages = {"targeted": selected}
    elif plan["requested"]:
        groups, _ = load_config(step)
        if plan["effective"]:
            members = {file for files in groups.values() for file in files}
            actual = {item.path.name for item in items}
            if members != actual:
                raise pytest.UsageError(
                    f"Unmapped model test modules: {members ^ actual}"
                )
            enabled = {file for name in plan["effective"] for file in groups[name]}
            selected = [item for item in items if item.path.name in enabled]
            omitted = [item for item in items if item.path.name not in enabled]
            if not selected:
                raise pytest.UsageError("Empty model collection selection")
        if inventory is not None and scope != "legacy" and plan["effective"]:
            eligible = {item.path.name for item in selected} & scoped_modules(
                inventory, scope
            )
            unavailable = sorted(
                name
                for name in plan["requested"]
                if not eligible.intersection(groups[name])
            )
            if unavailable:
                raise pytest.UsageError(
                    f"Requested model collections have no tests in {scope} scope: "
                    f"{unavailable}"
                )
        stages = _ordered_stages(selected, groups, plan)
    else:
        stages = {"full": selected}
    if inventory is not None and scope != "legacy":
        scope_modules = scoped_modules(inventory, scope)
        stages = {
            name: [item for item in stage if item.path.name in scope_modules]
            for name, stage in stages.items()
        }
    if raw_shard := os.environ.get("FORGE_NATIVE_SHARD"):
        modules = json.loads(raw_shard)
        available = {item.path.name for stage in stages.values() for item in stage}
        if (
            scope != "primary"
            or (plan["requested"] and plan.get("selection_kind") != "paths")
            or not isinstance(modules, list)
            or not modules
            or any(not isinstance(name, str) for name in modules)
            or len(modules) != len(set(modules))
            or not set(modules) <= available
        ):
            raise pytest.UsageError("Invalid native qualification shard")
        stages = {
            name: [item for item in stage if item.path.name in modules]
            for name, stage in stages.items()
        }
    selected = [item for stage in stages.values() for item in stage]
    if not selected:
        raise pytest.UsageError("Empty native qualification selection")
    chosen = set(selected)
    omitted = [item for item in items if item not in chosen]
    items[:] = selected
    if omitted:
        config.hook.pytest_deselected(items=omitted)
    payload = {
        **plan,
        "native_scope": scope,
        "retired": [
            item.nodeid
            for item in omitted
            if inventory is not None and item.path.name in inventory["retired"]
        ],
        "collected": all_ids,
        "selected": [item.nodeid for item in selected],
        "omitted": [item.nodeid for item in omitted],
        "stages": {
            name: [item.nodeid for item in stage] for name, stage in stages.items()
        },
    }
    report.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _ordered_stages(
    items: list[pytest.Item], groups: dict[str, list[str]], plan: dict[str, Any]
) -> dict[str, list[pytest.Item]]:
    """Prioritize affected tests, then smoke, then the required remainder.

    No test runs twice. An escalated plan retains every collected test.
    Focused fail-fast stops before later stages when an earlier test fails.
    """
    smoke_names = {"core", "primary-smoke"} & set(groups)
    target_names = (set(plan["requested"]) | set(plan["effective"])) - smoke_names
    targets = {file for name in target_names for file in groups[name]}
    smoke = {file for name in smoke_names for file in groups[name]}
    stages: dict[str, list[pytest.Item]] = {
        "targeted": [],
        "smoke": [],
        "full": [],
    }
    for item in items:
        name = item.path.name
        stage = "targeted" if name in targets else "smoke" if name in smoke else "full"
        stages[stage].append(item)
    return stages


def _isolated_pr(root: Path, step: Path) -> bool:
    """Accept only a verified merge-parent comparison; missing evidence is broad."""
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
        return False
    try:
        parents = subprocess.check_output(
            ["git", "rev-list", "--parents", "-n1", "HEAD"], cwd=root, text=True
        ).split()
        if len(parents) != 3:
            return False
        existing = subprocess.check_output(
            ["git", "ls-tree", "--name-only", parents[1], step.name],
            cwd=root,
            text=True,
        ).strip()
        if existing:
            return False
        paths = subprocess.check_output(
            ["git", "diff", "--name-only", parents[1], parents[0]],
            cwd=root,
            text=True,
        ).splitlines()
    except (OSError, subprocess.CalledProcessError):
        return False
    return bool(paths) and all(
        path.startswith((step.name + "/", "docs/")) or path in {"build.yml", "ci.yml"}
        for path in paths
    )


def _same_build_config(previous: Path, step: Path) -> bool:
    """Only the project name may differ between otherwise equal build configs."""
    try:
        before = tomllib.loads((previous / "pyproject.toml").read_text())
        after = tomllib.loads((step / "pyproject.toml").read_text())
        before["project"].pop("name", None)
        after["project"].pop("name", None)
    except (OSError, KeyError, TypeError, ValueError):
        return False
    return before == after


def _changed_paths(previous: Path, step: Path) -> tuple[str, ...]:
    def files(owner: Path) -> dict[str, Path]:
        # Layered tests share fixtures and oracles outside the native roots.
        # Unknown helper dependencies must not silently narrow qualification.
        folders = (
            (owner / "src", owner / "tests")
            if layered(owner)
            else (owner / "src", *native_roots(owner))
        )
        return {
            path.relative_to(owner).as_posix(): path
            for folder in folders
            for path in folder.rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        }

    before, after = files(previous), files(step)
    return tuple(
        path
        for path in sorted(before.keys() | after.keys())
        if path not in before
        or path not in after
        or before[path].read_bytes() != after[path].read_bytes()
    )


def _shared(path: str) -> bool:
    return path.startswith(
        (
            "src/forge/ir/",
            "src/forge/shared/",
            "src/forge/model_",
            "src/forge/forge.py",
            "src/forge/backend/solidcraft/backend.py",
            "src/forge/backend/solidcraft/session.py",
            "src/forge/backend/solidcraft/connector.py",
            "src/forge/backend/solidcraft/embedded_connector.py",
            "src/forge/backend/solidcraft/translators/shape.py",
        )
    )
