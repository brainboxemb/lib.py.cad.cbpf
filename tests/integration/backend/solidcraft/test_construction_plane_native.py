"""Verify native explicit sketch frame and associative saved geometry from IR."""

import math

import pytest

from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.rectangle import Rectangle2DIR
from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.geometry import Plane


@pytest.mark.verifies("VER-SC-FRAME-SAVED-EDIT", id="TEST-SC-FRAME-SAVED-EDIT")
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
    model = ModelIR((Shape3DIR(ExtrudeIR(sketch, depth), name="Prism"),))
    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (sketch_id,) = result.created_sketches
        _verify(backend, native_query, sketch_id, 8, 4)
        assert not any(
            item.to_dict()["command"] == "solid.move" for item in backend.last_commands
        )
        backend.save(output / "model.sc")

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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


def test_native_explicit_diagonal_mirror(native_case, native_session, native_query):
    """Check the existing native plane-or-face contract without adding public API.

    Given: A 4 x 2 x 6 asymmetric box centered at (10, 2, 1).
    When: SolidCraft mirrors the body across the plane x = y, saves and reopens.
    Then: The separate mirrored body swaps X and Y coordinates and dimensions.
    """
    output, command = native_case("explicit_diagonal_mirror")
    seed = Shape3DIR(BoxIR(4, 2, 6), position=(10, 2, 1), name="Seed")
    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed,)))
        result = native_query(
            backend,
            "solid.mirror",
            {
                "bodies": ["Seed"],
                "plane": {"origin": [0, 0, 0], "normal": [1, -1, 0]},
                "combine": False,
                "body_name": "Reflected",
            },
        )
        assert result["created_bodies"] == ["Reflected"]
        _verify_mirror(backend)
        backend.save(output / "model.sc")
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_mirror(backend)


def _verify_mirror(backend):
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Seed", "Reflected"}
    for body in bodies.values():
        assert body.closed
        assert body.volume_mm3 == pytest.approx(48)
    assert bodies["Seed"].minimum == pytest.approx((8, 1, -2))
    assert bodies["Seed"].maximum == pytest.approx((12, 3, 4))
    assert bodies["Reflected"].minimum == pytest.approx((1, 8, -2))
    assert bodies["Reflected"].maximum == pytest.approx((3, 12, 4))
