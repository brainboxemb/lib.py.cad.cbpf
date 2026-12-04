"""Native edit proof for parameter-driven sketch positions."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Circle2D, Parameter, Rectangle2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_moved_hole_parameter():
    output, command = _runtime("parameter_moved_hole")
    offset = Parameter("offset_mm", -10)
    with Sketch("Plate") as sketch:
        Rectangle2D(60, 40)
        Circle2D(d=8).move(x=offset)
    model = ModelIR((sketch.extrude(10).to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            identity = result.created_sketches[0]
            before = _query(backend, "sketch.inspect", {"sketch": identity})
            _verify_center(before, -10)
            changed = _query(
                backend,
                "parameters.change",
                {"name": "offset_mm", "expression": 15},
            )
            assert changed["errors"] == []
            after = _query(backend, "sketch.inspect", {"sketch": identity})
            _verify_center(after, 15)
            (body,) = forge.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx((2400 - 16 * math.pi) * 10)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _verify_center(sketch, expected):
    (circle,) = [curve for curve in sketch["curves"] if curve["type"] == "circle"]
    assert circle["center_at"] == pytest.approx([expected, 0], abs=1e-6)
    assert circle["radius"] == pytest.approx(4)
