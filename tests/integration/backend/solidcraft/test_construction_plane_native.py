"""Verify native explicit sketch frame and associative saved geometry from IR."""

import math

import pytest

from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.parameter import ParameterIR
from forge.ir.primitives2d.rectangle import Rectangle2DIR
from forge.ir.scalar import LiteralIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import SketchIR
from forge.shared.geometry import Plane


def test_native_rotated_positioned_sketch(native_case, native_session, native_query):
    """Prove an editable oblique extrusion without post-extrusion movement.

    Given: A centered 12 x 6 rectangle, owner-local origin (2, 3, elevation)
      and a fixed 45 degree Y rotation.
    When: Extrude 4 mm, save, reopen and edit elevation and depth.
    Then: The native sketch frame and exact prism bounds follow both edits.
    """
    output, command = native_case("construction_plane")
    elevation = ParameterIR("elevation_mm", LiteralIR(8), "mm")
    depth = ParameterIR("depth_mm", LiteralIR(4), "mm")
    sketch = SketchIR(
        "Tilted",
        Plane.XY,
        (Rectangle2DIR(12, 6),),
        origin=(2, 3, elevation),
        rotation=(0, 45, 0),
    )
    model = ModelIR((ShapeIR(ExtrudeIR(sketch, depth), name="Prism"),))
    with native_session(output, command) as backend:
        result = backend.execute(model)
        (sketch_id,) = result.created_sketches
        _verify(backend, native_query, sketch_id, 8, 4)
        assert not any(
            item.to_dict()["command"] == "solid.move" for item in backend.last_commands
        )
        backend.save(output / "model.sc")

    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, native_query, sketch_id, 8, 4)
        for name, value in (("elevation_mm", 11), ("depth_mm", 7)):
            changed = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
        _verify(backend, native_query, sketch_id, 11, 7)
        backend.save(output / "edited.sc")


def _verify(backend, query, sketch_id, elevation, depth):
    q = math.sqrt(0.5)
    observed = query(backend, "sketch.inspect", {"sketch": sketch_id})["world_plane"]
    assert observed["origin"] == pytest.approx((2, 3, elevation))
    assert observed["x_dir"] == pytest.approx((q, 0, -q))
    assert observed["y_dir"] == pytest.approx((0, 1, 0))
    (body,) = backend.measure()
    assert body.closed and body.name == "Prism"
    assert body.volume_mm3 == pytest.approx(72 * depth)
    assert body.minimum == pytest.approx((2 - 6 * q, 0, elevation - 6 * q))
    assert body.maximum == pytest.approx(
        (2 + (6 + depth) * q, 6, elevation + (6 + depth) * q)
    )
