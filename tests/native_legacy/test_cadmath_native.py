"""Qualify native expression functions and numeric convention."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Parameter, cadmath, num
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_native_math_parameter_edit():
    output, command = _runtime("parameter_math")
    folder = Path(__file__).resolve().parents[2] / "examples/parameter_math"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            table = _table(backend)
            for name, value in {
                "limited_mm": 50,
                "large_mm": 8,
                "root_ratio": 2,
                "rounded_ratio": 4,
                "floored_ratio": 4,
                "angle_deg": 45,
            }.items():
                assert table[name]["value"] == pytest.approx(value)
            (before,) = forge.measure()
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
            assert before.volume_mm3 == pytest.approx(50 * 8 * 20)
            changed = _query(
                backend,
                "parameters.change",
                {"changes": {"width_mm": 40, "scale_ratio": 9, "rise_ratio": 0}},
            )
            assert changed["errors"] == []
            (after,) = forge.measure()
            assert after.volume_mm3 == pytest.approx(40 * 8 * 30)
            assert after.minimum == pytest.approx((-20, -4, -15), abs=1e-6)
            assert after.maximum == pytest.approx((20, 4, 15), abs=1e-6)
            (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
            (output / "execution.json").write_text(
                json.dumps(
                    {
                        **asdict(result),
                        "status": "passed",
                        "commands": [c.to_dict() for c in backend.last_commands],
                    },
                    indent=2,
                )
            )
            (output / "verification.json").write_text(
                json.dumps(
                    {
                        "result": "passed",
                        "execution_id": result.execution_id,
                        "bodies": [asdict(before)],
                        "edited": [asdict(after)],
                        "parameters": table,
                    },
                    indent=2,
                )
            )
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def test_native_round_ties():
    output, command = _runtime("parameter_math_round_ties")
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        cases = ((2.5, 3), (3.5, 4), (-2.5, -3), (-3.5, -4))
        for index, (value, expected) in enumerate(cases):
            name = f"tie_{index}"
            result = _query(
                backend,
                "parameters.add",
                {"name": name, "expression": f"round({value})", "unit": ""},
            )
            assert result["value"] == expected, result
            assert cadmath.round(value) == expected
            assert num(cadmath.round(Parameter(name, value))) == expected
