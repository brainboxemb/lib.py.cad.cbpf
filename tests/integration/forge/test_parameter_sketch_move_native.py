"""Geometry after editing a parameter-driven sketch position in SolidCraft."""

import json
import math

import pytest

from cbpf import Circle2D, Parameter, Rectangle2D, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


def test_native_moved_hole_parameter(native_case, native_query):
    """Given: A plate sketch with a parameter-driven circular hole center.
    When: Edit the offset from -10 to 15 mm in SolidCraft.
    Then: The center changes; the radius and final plate volume match.
    """
    output, command = native_case("parameter_moved_hole")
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
            before = native_query(backend, "sketch.inspect", {"sketch": identity})
            _verify_center(before, -10)
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "offset_mm", "expression": 15},
            )
            assert changed["errors"] == []
            after = native_query(backend, "sketch.inspect", {"sketch": identity})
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
