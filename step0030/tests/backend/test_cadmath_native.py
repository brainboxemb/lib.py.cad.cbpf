"""Qualify native expression functions and numeric convention."""

import json

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Box, Parameter, cadmath
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_math_parameter_edit():
    output, command = _runtime("parameter_math")
    width = Parameter("width_mm", 60)
    signed = Parameter("signed_mm", -8)
    ratio = Parameter("scale_ratio", 4)
    rise = Parameter("rise_ratio", 1)
    limited = Parameter("limited_mm", cadmath.min(width, 50, 70))
    large = Parameter("large_mm", cadmath.max(cadmath.abs(signed), 6))
    root = Parameter("root_ratio", cadmath.sqrt(ratio))
    rounded = Parameter("rounded_ratio", cadmath.round(ratio))
    floored = Parameter("floored_ratio", cadmath.floor(ratio))
    angle = Parameter("angle_deg", cadmath.atan(rise))
    shape = Box(limited, large, 10 * root / rounded * floored).rotate(z=angle)
    model = ModelIR((shape.to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            forge.execute(model)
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
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
