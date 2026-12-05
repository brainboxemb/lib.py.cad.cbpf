"""Public Forge integration: associative historical XZ cap joins and cuts."""

import math

import pytest

from forge import (
    Axis,
    Box,
    Circle2D,
    Direction,
    Faces,
    ForgeError,
    Loft,
    Parameter,
    Plane,
    Rectangle2D,
    Sketch,
)
from forge.backend.solidcraft.faces import select_face
from forge.ir import ModelIR


@pytest.mark.parametrize("patterned", [False, True])
def test_historical_xz_caps_join_cut_and_saved_edit(
    native_case, native_query, forge_session, patterned
):
    """Keep the original base front even when a later feature protrudes.

    Given: A 60 x 40 XZ base, named depth 10, and historical cap references.
    When: Join a back guide and a front boss, then cut on the original front;
          save, reopen, change depth to 14 and restore to 10.
    Then: One closed body retains both historical sketch frames and the
          independently calculated material volume at every depth.
    """
    output, command = native_case(f"historical_xz_caps_{patterned}")
    depth = Parameter("depth_mm", 10)
    with Sketch("Base", plane=Plane.XZ) as base_sketch:
        Rectangle2D(60, 40)
    base = base_sketch.extrude(depth, name="Center")
    with Sketch("Guide", plane=base.back) as guide:
        if patterned:
            seed = Rectangle2D(10, 10).move(x=10)
            guide.mirror(seed, Axis.Y)
        else:
            Rectangle2D(20, 10)
    body = base + guide.extrude(3)
    body = body + Box(10, 4, 10).move(x=-20, y=-depth - 2)
    mark_count = 2 if patterned else 1
    with Sketch("Marks", plane=base.front) as marks:
        if patterned:
            seed = Circle2D(d=4).move(x=10)
            marks.linear_pattern(seed, count=2, spacing=8, direction=Axis.X)
        else:
            Circle2D(d=4).move(x=15)
    body = body - marks.extrude(2, dir=Direction.NEGATIVE)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        assert len(result.created_sketches) == 3
        (initial,) = forge.measure()
        name = result.created_bodies[0]
        observed_faces = native_query(backend, "model.faces", {"body": name})
        with pytest.raises(ForgeError) as caught:
            select_face(body.face(Faces.FRONT), name, observed_faces)
        assert caught.value.code == "AMBIGUOUS_FACE"
        frames = [
            native_query(backend, "sketch.inspect", {"sketch": identity})["plane"]
            for identity in result.created_sketches[1:]
        ]
        forge.save(output / "model.sc")
    assert initial.closed
    assert frames[0]["origin"] == pytest.approx((0, 0, 0))
    assert frames[1]["origin"] == pytest.approx((0, -10, 0))
    assert frames[0]["y_dir"] == pytest.approx((0, 0, -1))
    assert frames[1]["y_dir"] == pytest.approx((0, 0, 1))
    assert initial.volume_mm3 == pytest.approx(
        60 * 40 * 10 + 600 + 400 - mark_count * 8 * math.pi
    )

    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for value in (14, 10):
            changed = native_query(
                reopened, "parameters.change", {"name": "depth_mm", "expression": value}
            )
            assert changed["errors"] == []
            (observed,) = fresh.measure()
            assert observed.closed
            assert observed.volume_mm3 == pytest.approx(
                60 * 40 * value + 600 + 400 - mark_count * 8 * math.pi
            )
            plane = native_query(
                reopened, "sketch.inspect", {"sketch": result.created_sketches[-1]}
            )["plane"]
            assert plane["origin"] == pytest.approx((0, -value, 0))


@pytest.mark.parametrize(
    ("plane", "direction", "low", "high", "axis", "x_dir", "y_dir"),
    [
        (Plane.XY, Direction.NEGATIVE, "bottom", "top", 2, (1, 0, 0), (0, 1, 0)),
        (Plane.YZ, Direction.BOTH, "left", "right", 0, (0, 1, 0), (0, 0, 1)),
    ],
)
def test_signed_translated_caps_saved_edit(
    native_case,
    native_query,
    forge_session,
    plane,
    direction,
    low,
    high,
    axis,
    x_dir,
    y_dir,
):
    """Prove the remaining four world-cardinal cap directions natively.

    Given: A standard-plane extrusion with a sketch offset, a symbolic
           signed extent and a symbolic body translation.
    When: Join a guide on its low cap, cut on its high historical cap, save,
          reopen, edit both parameters and restore.
    Then: Both authored frames and the independently calculated closed-body
          volume follow the edited values without native topology picks.
    """
    output, command = native_case(f"historical_caps_{low}_{high}")
    depth = Parameter("depth_mm", 10)
    shift = Parameter("shift_mm", 5)
    with Sketch("Base", plane=plane, offset=3) as base_sketch:
        Rectangle2D(60, 40)
    base = base_sketch.extrude(depth, dir=direction)
    base = base.move(z=shift) if axis == 2 else base.move(x=shift)
    with Sketch("Guide", plane=getattr(base, low)) as guide:
        Rectangle2D(20, 10)
    body = base + guide.extrude(3)
    with Sketch("Marks", plane=getattr(base, high)) as marks:
        Circle2D(d=4).move(x=15)
    body = body - marks.extrude(2, dir=Direction.NEGATIVE)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        assert len(result.created_sketches) == 3
        _verify_signed_caps(
            forge,
            backend,
            native_query,
            result.created_sketches[1:],
            direction,
            axis,
            x_dir,
            y_dir,
            10,
            5,
        )
        forge.save(output / "model.sc")

    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for depth_value, shift_value in ((14, 8), (10, 5)):
            for name, value in (("depth_mm", depth_value), ("shift_mm", shift_value)):
                changed = native_query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _verify_signed_caps(
                fresh,
                reopened,
                native_query,
                result.created_sketches[1:],
                direction,
                axis,
                x_dir,
                y_dir,
                depth_value,
                shift_value,
            )


def _verify_signed_caps(
    forge, backend, query, sketches, direction, axis, x_dir, y_dir, depth, shift
):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(60 * 40 * depth + 600 - 8 * math.pi)
    bounds = (-depth, 0) if direction is Direction.NEGATIVE else (-depth / 2, depth / 2)
    for index, (identity, bound) in enumerate(zip(sketches, bounds, strict=True)):
        plane = query(backend, "sketch.inspect", {"sketch": identity})["plane"]
        expected = [0, 0, 0]
        expected[axis] = 3 + shift + bound
        assert plane["origin"] == pytest.approx(expected)
        assert plane["x_dir"] == pytest.approx(x_dir)
        assert plane["y_dir"] == pytest.approx(
            y_dir if index else tuple(-value for value in y_dir)
        )


def test_rotated_cap_and_side_datum_saved_edit(
    native_case, native_query, forge_session
):
    """Prove the literal rotated body-local cap and side frames.

    Given: A symmetric XY extrusion with symbolic width and thickness.
    When: Rotate around Y by 90 degrees, add on its local top and cut on
          its local right; save, reopen, edit both dimensions and restore.
    Then: The complete frames follow the authored rotation and dimensions,
          with one closed body and independent material volume.
    """
    output, command = native_case("rotated_extrusion_datums")
    width = Parameter("width_mm", 60)
    depth = Parameter("depth_mm", 10)
    with Sketch("Base", plane=Plane.XY) as base_sketch:
        Rectangle2D(width, 40)
    base = base_sketch.extrude(depth, dir=Direction.BOTH).rotate(y=90)
    with Sketch("Guide", plane=base.top) as guide:
        Rectangle2D(10, 10)
    body = base + guide.extrude(3)
    with Sketch("Side mark", plane=base.right) as marks:
        Circle2D(d=4)
    body = body - marks.extrude(2, dir=Direction.NEGATIVE)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        assert len(result.created_sketches) == 3
        _verify_rotated(
            forge, backend, native_query, result.created_sketches[1:], 60, 10
        )
        forge.save(output / "model.sc")

    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for width_value, depth_value in ((68, 14), (60, 10)):
            for name, value in (("width_mm", width_value), ("depth_mm", depth_value)):
                changed = native_query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _verify_rotated(
                fresh,
                reopened,
                native_query,
                result.created_sketches[1:],
                width_value,
                depth_value,
            )


def _verify_rotated(forge, backend, query, sketches, width, depth):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(width * 40 * depth + 300 - 8 * math.pi)
    expected = (
        ((depth / 2, 0, 0), (0, 0, -1), (0, 1, 0)),
        ((0, 0, -width / 2), (0, 1, 0), (1, 0, 0)),
    )
    for identity, (origin, x_dir, y_dir) in zip(sketches, expected, strict=True):
        plane = query(backend, "sketch.inspect", {"sketch": identity})["plane"]
        assert plane["origin"] == pytest.approx(origin)
        assert plane["x_dir"] == pytest.approx(x_dir)
        assert plane["y_dir"] == pytest.approx(y_dir)


def test_current_union_datum_switches_support_after_saved_edit(
    native_case, native_query, forge_session
):
    """Distinguish a current union support from either historical operand.

    Given: Two partly overlapping XY extrusions with independently editable
           heights and an exact symbolic maximum for their union support.
    When: Cut at the current top and the historical left top, then edit
          the heights so the taller operand changes, and restore.
    Then: Both cuts stay on their intended planes, and one closed body
          retains the independently calculated volume.
    """
    output, command = native_case("current_union_datum")
    left_depth = Parameter("left_depth_mm", 10)
    right_depth = Parameter("right_depth_mm", 14)
    with Sketch("Left") as left_sketch:
        Rectangle2D(40, 40).move(x=-10)
    left = left_sketch.extrude(left_depth)
    with Sketch("Right") as right_sketch:
        Rectangle2D(40, 40).move(x=10)
    right = right_sketch.extrude(right_depth)
    joined = left + right
    with Sketch("Current top", plane=joined.top) as current:
        Circle2D(d=4)
    body = joined - current.extrude(2, dir=Direction.NEGATIVE)
    with Sketch("Historical top", plane=left.top) as historical:
        Circle2D(d=4).move(x=-20)
    body = body - historical.extrude(2, dir=Direction.NEGATIVE)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        assert len(result.created_sketches) == 4
        _verify_union(forge, backend, native_query, result.created_sketches[2:], 10, 14)
        forge.save(output / "model.sc")

    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for a, b in ((16, 12), (10, 14)):
            for name, value in (("left_depth_mm", a), ("right_depth_mm", b)):
                changed = native_query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _verify_union(
                fresh, reopened, native_query, result.created_sketches[2:], a, b
            )


def _verify_union(forge, backend, query, sketches, a, b):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        1600 * (a + b) - 800 * min(a, b) - 16 * math.pi
    )
    for identity, height in zip(sketches, (max(a, b), a), strict=True):
        plane = query(backend, "sketch.inspect", {"sketch": identity})["plane"]
        assert plane["origin"] == pytest.approx((0, 0, height))
        assert plane["x_dir"] == pytest.approx((1, 0, 0))
        assert plane["y_dir"] == pytest.approx((0, 1, 0))


def test_standalone_extrusion_datum_remains_associative(
    native_case, native_query, forge_session
):
    """Do not freeze an extrusion datum when creating a standalone sketch.

    Given: An authored XZ base of symbolic depth and a sketch on its front.
    When: Execute only the standalone sketch, save, reopen and edit depth.
    Then: The plane follows the parameter without creating the base solid.
    """
    output, command = native_case("standalone_extrusion_datum")
    depth = Parameter("depth_mm", 10)
    with Sketch("Base", plane=Plane.XZ) as base_sketch:
        Rectangle2D(60, 40)
    base = base_sketch.extrude(depth)
    with Sketch("Standalone", plane=base.front) as sketch:
        Circle2D(d=4)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((sketch.to_ir(),)))
        assert result.created_bodies == ()
        (identity,) = result.created_sketches
        plane = native_query(backend, "sketch.inspect", {"sketch": identity})["plane"]
        assert plane["origin"] == pytest.approx((0, -10, 0))
        forge.save(output / "model.sc")

    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for value in (14, 10):
            changed = native_query(
                reopened, "parameters.change", {"name": "depth_mm", "expression": value}
            )
            assert changed["errors"] == []
            plane = native_query(reopened, "sketch.inspect", {"sketch": identity})[
                "plane"
            ]
            assert plane["origin"] == pytest.approx((0, -value, 0))
            assert plane["x_dir"] == pytest.approx((1, 0, 0))
            assert plane["y_dir"] == pytest.approx((0, 0, 1))
        assert fresh.measure() == ()


@pytest.mark.verifies("VER-LOFT-COMPOSITE-DATUM", id="TEST-LOFT-COMPOSITE-DATUM")
def test_box_loft_current_top_saved_edit(native_case, native_query, forge_session):
    """Given: A box joined to an independently editable rectangular loft.
    When: Cut on the current top, save, reopen, change loft height and restore.
    Then: The exact authored cap and one closed body follow the edited height.
    """
    output, command = native_case("box_loft_current_top")
    height = Parameter("loft_height_mm", 10)
    base = Box(60, 40, 5, anchor="bottom")
    with Sketch("Lower section", offset=5) as lower:
        Rectangle2D(60, 40)
    with Sketch("Upper section", offset=5 + height) as upper:
        Rectangle2D(40, 20)
    joined = base + Loft([lower, upper])
    with Sketch("Current top", plane=joined.top) as cut:
        Circle2D(d=4)
    body = joined - cut.extrude(2, dir=Direction.NEGATIVE)
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        identity = result.created_sketches[-1]
        _verify_box_loft_top(forge, backend, native_query, identity, 10)
        forge.save(output / "model.sc")

    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        for value in (14, 10):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "loft_height_mm", "expression": value},
            )
            assert changed["errors"] == []
            _verify_box_loft_top(fresh, backend, native_query, identity, value)


def _verify_box_loft_top(forge, backend, query, identity, height):
    (body,) = forge.measure()
    assert body.closed
    assert body.maximum == pytest.approx((30, 20, 5 + height))
    assert body.minimum == pytest.approx((-30, -20, 0))
    assert body.volume_mm3 == pytest.approx(
        12000 + height * (2400 - 1000 + 400 / 3) - 8 * math.pi
    )
    plane = query(backend, "sketch.inspect", {"sketch": identity})["plane"]
    assert plane["origin"] == pytest.approx((0, 0, 5 + height))
    assert plane["x_dir"] == pytest.approx((1, 0, 0))
    assert plane["y_dir"] == pytest.approx((0, 1, 0))
