"""Probe associative three-point arc editing in the approved S30 scope."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import ArcTo, Close, Parameter, Path2D, Start
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_parametric_semicircle_arc():
    output, command = _runtime("parameter_arc_probe")
    radius = Parameter("radius_mm", 10)
    path = Path2D(
        [Start(0, 0), ArcTo(through=(radius, radius), end=(2 * radius, 0)), Close()]
    )
    model = ModelIR((path.extrude(10).to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            (before,) = forge.measure()
            assert before.volume_mm3 == pytest.approx(math.pi * 100 / 2 * 10)
            changed = _query(
                backend, "parameters.change", {"name": "radius_mm", "expression": 15}
            )
            assert changed["errors"] == []
            (after,) = forge.measure()
            sketch = _query(
                backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
            )
            (output / "edited-sketch.json").write_text(json.dumps(sketch, indent=2))
            print(json.dumps({"after": after.volume_mm3, "sketch": sketch}))
            assert after.closed
            assert after.minimum == pytest.approx((0, 0, 0), abs=1e-6)
            assert after.maximum == pytest.approx((30, 15, 10), abs=1e-6)
            assert after.volume_mm3 == pytest.approx(math.pi * 225 / 2 * 10)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
