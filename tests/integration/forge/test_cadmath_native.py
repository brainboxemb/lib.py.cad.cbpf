"""Qualify native expression functions and numeric convention."""

import json
from dataclasses import asdict

import pytest

from forge import Parameter, cadmath, num


def test_native_math_parameter_edit(
    native_case, native_query, forge_session, snapshot_examples
):
    """Given: The documented model using native math expressions.
    When: Execute and atomically edit independent driving parameters.
    Then: Exact evaluated values, volume and edited bounds agree.
    """
    output, command = native_case("parameter_math")
    folder = snapshot_examples / "parameter_math"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
        result = forge.execute(model)
        assert not result.simulated
        response = native_query(backend, "parameters.list", {"filter": "user"})
        assert response["cycles"] == []
        table = {row["name"]: row for row in response["parameters"]}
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
        changed = native_query(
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


def test_native_round_ties(native_case, native_query, forge_session):
    """Given: Positive and negative half-integer values.
    When: Evaluate round in the native parameter engine and Forge CADMath.
    Then: Both agree with independently specified tie results.
    """
    output, command = native_case("parameter_math_round_ties")
    with forge_session(output, command) as (forge, backend):
        cases = ((2.5, 3), (3.5, 4), (-2.5, -3), (-3.5, -4))
        for index, (value, expected) in enumerate(cases):
            name = f"tie_{index}"
            result = native_query(
                backend,
                "parameters.add",
                {"name": name, "expression": f"round({value})", "unit": ""},
            )
            assert result["value"] == expected, result
            assert cadmath.round(value) == expected
            assert num(cadmath.round(Parameter(name, value))) == expected
