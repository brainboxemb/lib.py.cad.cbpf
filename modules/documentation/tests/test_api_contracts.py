"""Validate each selected snapshot's public modeling contract against source."""

import os
import time
from pathlib import Path

import griffe
import pytest

from forge_dev_tools.layout import discover_steps, package_name, step_name
from forge_dev_tools.modeling_api import (
    _default_matches,
    _syntax,
    load_contract,
    validate_bindings,
)

ROOT = Path(__file__).resolve().parents[3]


def _contract_steps() -> list[Path]:
    scope = os.environ.get("FORGE_CONTRACT_SCOPE", "all")
    assert scope in {"all", "active"}
    if scope == "active":
        step = Path(os.environ["FORGE_STEP"]).resolve()
        assert (step == ROOT or step.parent == ROOT) and step.is_dir()
        steps = [step]
    else:
        steps = list(discover_steps(ROOT).values())
    return [step for step in steps if (step / "api/modeling").is_dir()]


@pytest.mark.parametrize("step", _contract_steps(), ids=step_name)
def test_real_contracts_and_bindings(step: Path, capsys) -> None:
    started = time.perf_counter()
    operations = load_contract(step)
    parsed = time.perf_counter()
    if step == ROOT and os.environ.get("FORGE_CONTRACT_SCOPE") == "active":
        # The independent ordered inventory also guards the generated document
        # after native evidence is collected. Reject a stale expectation here.
        expected = (
            (step / "tests/integration/fixtures/modeling-operation-ids.txt")
            .read_text(encoding="utf-8")
            .splitlines()
        )
        assert [operation["id"] for operation in operations] == expected
        # A comma in unquoted flow YAML can parse prose as a null mapping key.
        # Apply the regression only to the current source, not historical YAML.
        for operation in operations:
            for parameters in [
                operation["parameters"],
                *operation.get("overloads", []),
            ]:
                for parameter in parameters:
                    invalid = [
                        key
                        for key in parameter
                        if not isinstance(key, str) or not key.isidentifier()
                    ]
                    assert not invalid, (operation["id"], parameter["name"], invalid)
    package = griffe.load(
        package_name(step),
        search_paths=[step / "src"],
        allow_inspection=False,
        resolve_aliases=True,
    )
    loaded = time.perf_counter()
    validate_bindings(step, package, operations)
    checked = time.perf_counter()
    if step_name(step) <= "step0010":
        assert operations[0]["id"] == "primitives.box"
    elif step_name(step) <= "step0027":
        assert operations[0]["id"] == "primitives2d.circle"
    else:
        assert operations[0]["id"] == "primitives2d.arc-by"
    if step_name(step) <= "step0007":
        assert operations[0]["syntax"] == "Box(length, width, height)"
    elif step_name(step) == "step0008":
        assert operations[0]["syntax"] == (
            "Box(length, width, height, *, anchor=Anchor.CENTER)"
        )
    with capsys.disabled():
        print(
            f"API contract {step_name(step)}: YAML {parsed - started:.3f}s, "
            f"Griffe {loaded - parsed:.3f}s, bindings {checked - loaded:.3f}s"
        )


def test_exact_tuple_default_contract():
    """YAML sequence metadata represents an exact Python tuple, not a list."""
    spec = {
        "name": "origin",
        "type": "XYZ",
        "kind": "keyword-only",
        "default": [0, 0, 0],
        "default_kind": "tuple",
    }
    assert _default_matches("(0, 0, 0)", spec)
    assert not _default_matches("[0, 0, 0]", spec)
    assert not _default_matches("(0, 1, 0)", spec)
    assert not _default_matches("(0, 0)", spec)
    with pytest.raises(ValueError, match="YAML sequence"):
        _default_matches("(0, 0, 0)", spec | {"default": "0, 0, 0"})
    operation = {"name": "scale", "form": "method", "parameters": [spec]}
    assert _syntax(operation) == "shape.scale(*, origin=(0, 0, 0))"
