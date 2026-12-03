"""Validate independent step selection and failure strategy."""

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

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
) -> RunSelection:
    """Resolve all selection and strategy inputs before running checks."""
    explicit = selected_steps is not None or selected_layers is not None
    if targeted_feedback and not focus:
        raise ValueError("Targeted feedback requires exploratory focused mode")
    if active_step and (focus or explicit or all_steps):
        raise ValueError("Active-step qualification cannot be combined with selection")
    if all_steps and (focus or explicit):
        raise ValueError("Focus and all-steps are mutually exclusive")
    config = yaml.safe_load((root / "ci.yml").read_text(encoding="utf-8"))
    if config["schema"] != 1:
        raise ValueError("Unsupported CI schema")
    steps = config["steps"]
    if not isinstance(steps, dict) or not steps:
        raise ValueError("No configured steps")
    discovered = {
        path.name
        for path in root.iterdir()
        if re.fullmatch(r"step[0-9]{4}", path.name)
        and (path / "pyproject.toml").is_file()
    }
    if set(steps) != discovered:
        raise ValueError(f"Step owner mismatch: {set(steps) ^ discovered}")
    for layers in steps.values():
        _validate(layers, LAYERS)
    active = config.get("active_step", max(steps))
    if not isinstance(active, str) or active not in steps:
        raise ValueError(f"Unknown active step: {active!r}")
    active_names = config.get("active_steps", [active])
    if "active_step" in config and "active_steps" in config:
        raise ValueError("Choose active_step or active_steps, not both")
    _validate(active_names, tuple(steps))
    selected_strategy = config.get("run_strategy", "continue-on-error")
    _validate_strategy(selected_strategy)
    source = "ci.yml"
    models: tuple[str, ...] = ()
    risk_reason = ""
    override = root / "build.yml"
    if all_steps:
        selected_strategy = "continue-on-error"
        source = "all-steps default"
    elif focus and not explicit and branch not in {"main", "dev"} and override.exists():
        data = yaml.safe_load(override.read_text(encoding="utf-8"))
        required = {"schema", "branch", "steps", "layers"}
        optional = {"run_strategy", "model_collections", "risk_reason"}
        if not required <= set(data) <= required | optional:
            raise ValueError("Unknown or missing override keys")
        if data["schema"] != 1 or data["branch"] != branch:
            raise ValueError("Override schema or branch mismatch")
        _validate(data["steps"], tuple(steps))
        for step in data["steps"]:
            _validate(data["layers"], tuple(steps[step]))
        if "run_strategy" in data and focus and not explicit:
            selected_strategy = data["run_strategy"]
            _validate_strategy(selected_strategy)
            source = "build.yml"
        if "model_collections" in data or "risk_reason" in data:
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
            if focus and not explicit:
                models = tuple(requested)
                risk_reason = reason.strip()
        if focus and not explicit:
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
        targeted_feedback and bool(models),
    )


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
