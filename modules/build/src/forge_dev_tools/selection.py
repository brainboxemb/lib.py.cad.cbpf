"""Validate independent step selection and failure strategy."""

import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath

import yaml

from forge_dev_tools.layout import active_step_name, discover_steps
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import native_modules

STRATEGIES = ("fail-fast", "continue-on-error")
LAYERS = ("static", "unit", "integration", "docs", "backend")


@dataclass(frozen=True)
class RunSelection:
    """Resolved selection and run strategy for one qualification."""

    steps: dict[str, list[str]]
    strategy: str
    strategy_source: str
    mode: str
    scope: str = "all-steps"
    model_collections: tuple[str, ...] = ()
    risk_reason: str = ""
    targeted_feedback: bool = False
    automatic_draft: bool = False
    library_tests: tuple[str, ...] = ()


def select(
    root: Path,
    branch: str,
    focus: bool,
    *,
    all_steps: bool = False,
    active_step: bool = False,
    strategy: str | None = None,
    selected_steps: list[str] | None = None,
    selected_layers: list[str] | None = None,
    targeted_feedback: bool = False,
    auto_focus: bool = False,
) -> RunSelection:
    """Resolve all selection and strategy inputs before running checks."""
    explicit = selected_steps is not None or selected_layers is not None
    if auto_focus and (focus or explicit or all_steps or active_step):
        raise ValueError("Automatic draft feedback cannot be combined with selection")
    if auto_focus:
        focus = True
        targeted_feedback = True
    if targeted_feedback and not focus:
        raise ValueError("Targeted feedback requires exploratory focused mode")
    if active_step and (focus or explicit or all_steps):
        raise ValueError("Active-step qualification cannot be combined with selection")
    if all_steps and (focus or explicit):
        raise ValueError("Focus and all-steps are mutually exclusive")
    config = yaml.safe_load((root / "ci.yml").read_text(encoding="utf-8"))
    if config["schema"] != 1:
        raise ValueError("Unsupported CI schema")
    if "layers" in config:
        if {"steps", "active_step", "active_steps"} & config.keys():
            raise ValueError("Choose root layers or historical step selection")
        if not (root / "step.txt").is_file():
            raise ValueError("Root layers require step.txt")
        marker = active_step_name(root)
        if marker is None:
            raise ValueError("Root layers require step.txt")
        steps = {marker: config["layers"]}
    else:
        steps = config["steps"]
    if not isinstance(steps, dict) or not steps:
        raise ValueError("No configured steps")
    discovered = set(discover_steps(root))
    if set(steps) != discovered:
        raise ValueError(f"Step owner mismatch: {set(steps) ^ discovered}")
    ordered = (root / "modules/build").is_dir() and active_step_name(root) is not None
    for layers in steps.values():
        _validate(layers, LAYERS)
        if ordered:
            validate_layer_order(layers)
    active = config.get("active_step", max(steps))
    if not isinstance(active, str) or active not in steps:
        raise ValueError(f"Unknown active step: {active!r}")
    active_names = config.get("active_steps", [active])
    if "active_step" in config and "active_steps" in config:
        raise ValueError("Choose active_step or active_steps, not both")
    _validate(active_names, tuple(steps))
    full_active = {name: steps[name] for name in active_names}
    selected_strategy = config.get("run_strategy", "continue-on-error")
    _validate_strategy(selected_strategy)
    source = "ci.yml"
    models: tuple[str, ...] = ()
    library_tests: tuple[str, ...] = ()
    risk_reason = ""
    override = root / "build.yml"
    # Permanent lanes carry historical issue requests, never draft overrides.
    if auto_focus and (
        branch in {"main", "dev"}
        or not override.exists()
        or _inherited_override(root, override, branch)
    ):
        steps = {
            name: [
                layer for layer in steps[name] if layer in {"static", "unit", "docs"}
            ]
            for name in active_names
        }
        if any(not layers for layers in steps.values()):
            raise ValueError("Draft feedback needs an explicit build request")
        selected_strategy = "fail-fast"
        source = "automatic draft default"
    elif all_steps:
        selected_strategy = "continue-on-error"
        source = "all-steps default"
    elif focus and not explicit and branch not in {"main", "dev"} and override.exists():
        data = yaml.safe_load(override.read_text(encoding="utf-8"))
        required = {"schema", "branch", "steps", "layers"}
        optional = {"run_strategy", "model_collections", "risk_reason", "library_tests"}
        if (
            not isinstance(data, dict)
            or not required <= set(data) <= required | optional
        ):
            raise ValueError("Unknown or missing override keys")
        if data["schema"] != 1 or data["branch"] != branch:
            raise ValueError("Override schema or branch mismatch")
        _validate(data["steps"], tuple(steps))
        for step in data["steps"]:
            _validate(data["layers"], tuple(steps[step]))
        if "run_strategy" in data:
            selected_strategy = data["run_strategy"]
            _validate_strategy(selected_strategy)
            source = "build.yml"
        if "library_tests" in data:
            if {"model_collections", "risk_reason"} & set(data):
                raise ValueError("Choose library_tests instead of model collections")
            value = data["library_tests"]
            if value != "all":
                if (
                    active_step_name(root) is None
                    or data["steps"] != [active]
                    or "backend" not in data["layers"]
                ):
                    raise ValueError(
                        "library_tests paths require the active backend layer"
                    )
                library_tests = _library_paths(value)
                resolve_library_tests(root, library_tests)
        if "model_collections" in data or "risk_reason" in data:
            if (
                active_step_name(root) is not None
                and not (root / "model-collections.yml").is_file()
            ):
                raise ValueError("Use library_tests instead of model collections")
            requested = data.get("model_collections")
            reason = data.get("risk_reason")
            if (
                not isinstance(requested, list)
                or not requested
                or any(
                    not isinstance(name, str)
                    or not re.fullmatch(r"[a-z][a-z0-9_-]*", name)
                    for name in requested
                )
                or len(set(requested)) != len(requested)
                or not isinstance(reason, str)
                or not reason.strip()
                or len(data["steps"]) != 1
                or "backend" not in data["layers"]
            ):
                raise ValueError("Invalid model collections or missing risk reason")
            models = tuple(requested)
            risk_reason = reason.strip()
        steps = {step: data["layers"] for step in data["steps"]}
    elif focus and not explicit:
        raise ValueError(
            "Focused selection requires a branch-local build.yml or explicit selection"
        )
    if explicit:
        names = selected_steps if selected_steps is not None else list(steps)
        _validate(names, tuple(steps))
        if selected_layers is not None:
            for name in names:
                _validate(selected_layers, tuple(steps[name]))
        steps = {
            name: selected_layers if selected_layers is not None else steps[name]
            for name in names
        }
    if ordered:
        for layers in steps.values():
            validate_layer_order(layers)
    # A complete automatic draft on the modern root is the same execution
    # scope as ready qualification, not an exploratory subset. This does
    # not permit merging a draft or publishing a PR's evidence.
    if (
        auto_focus
        and active_step_name(root) is not None
        and len(full_active) == 1
        and not models
        and not library_tests
        and steps.keys() == full_active.keys()
        and all(
            set(layers) == set(LAYERS) == set(steps[name])
            and (not ordered or layers == steps[name])
            for name, layers in full_active.items()
        )
    ):
        steps = full_active
        focus = False
        active_step = True
        targeted_feedback = False
    if (focus or explicit) and source == "ci.yml":
        selected_strategy = "fail-fast"
        source = "focused default"
    if strategy is not None:
        _validate_strategy(strategy)
        selected_strategy = strategy
        source = "explicit"
    mode = (
        "all-steps"
        if all_steps
        else "focused"
        if focus or explicit
        else "qualification"
    )
    if active_step:
        steps = {name: steps[name] for name in active_names}
    scope = (
        "active-step"
        if active_step
        else "selected"
        if mode == "focused"
        else "all-steps"
    )
    return RunSelection(
        steps,
        selected_strategy,
        source,
        mode,
        scope,
        models,
        risk_reason,
        bool(library_tests) or (targeted_feedback and bool(models)),
        auto_focus,
        library_tests,
    )


def resolve_library_tests(step: Path, selectors: tuple[str, ...]) -> tuple[str, ...]:
    """Resolve every requested path to eligible primary test files."""
    inventory = load_scope(step)
    if inventory is None:
        raise ValueError("library_tests requires qualification.yml")
    root = (step / "tests").resolve()
    modules = {
        path.relative_to(step / "tests").as_posix()
        for name, path in native_modules(step).items()
        if name in inventory["primary"]
    }
    selected: set[str] = set()
    for selector in selectors:
        target = root / selector
        if not target.is_relative_to(root) or target.resolve() != target:
            raise ValueError(f"Unsafe library test path: {selector}")
        matches = {
            path
            for path in modules
            if (root / path == target and target.is_file())
            or (target.is_dir() and (root / path).is_relative_to(target))
        }
        if not matches or any(
            (root / path).resolve() != root / path or not (root / path).is_file()
            for path in matches
        ):
            raise ValueError(f"No eligible primary tests at: {selector}")
        selected.update(matches)
    if not selected:
        raise ValueError("Empty library test selection")
    return tuple(sorted(selected))


def validate_layer_order(layers: list[str]) -> None:
    """Reject native execution before any selected source layer."""
    if "backend" in layers and layers[-1] != "backend":
        raise ValueError("backend must follow all selected source layers")


def _library_paths(value: object) -> tuple[str, ...]:
    if not isinstance(value, list) or not value:
        raise ValueError("library_tests must be all or a non-empty list of paths")
    paths: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item or "\x00" in item:
            raise ValueError("Invalid library test path")
        normalized = item.replace("\\", "/").rstrip("/")
        path = Path(normalized)
        if (
            path.is_absolute()
            or PureWindowsPath(normalized).drive
            or not path.parts
            or ".." in path.parts
        ):
            raise ValueError(f"Unsafe library test path: {item}")
        canonical = path.as_posix()
        if canonical in paths:
            raise ValueError(f"Duplicate library test path: {canonical}")
        paths.append(canonical)
    return tuple(paths)


def _inherited_override(root: Path, override: Path, branch: str) -> bool:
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


def _validate(values: list[str], allowed: tuple[str, ...]) -> None:
    if (
        not isinstance(values, list)
        or not values
        or any(not isinstance(value, str) or value not in allowed for value in values)
        or len(set(values)) != len(values)
    ):
        raise ValueError(f"Invalid selection: {values!r}")


def _validate_strategy(value: str) -> None:
    if value not in STRATEGIES:
        raise ValueError(f"Invalid run strategy: {value!r}")
