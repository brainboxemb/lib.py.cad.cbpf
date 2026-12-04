"""Public Forge integration: associative historical XZ cap joins and cuts."""

import math

import pytest

from forge import Box, Circle2D, Direction, Parameter, Plane, Rectangle2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR


def test_historical_xz_caps_join_cut_and_saved_edit(native_case, native_query):
    """Keep the original base front even when a later feature protrudes.

    Given: A 60 x 40 XZ base, named depth 10, and historical cap references.
    When: Join a back guide and a front boss, then cut on the original front;
          save, reopen, change depth to 14 and restore to 10.
    Then: One closed body retains both historical sketch frames and the
          independently calculated material volume at every depth.
    """
    output, command = native_case("historical_xz_caps")
    depth = Parameter("depth_mm", 10)
    with Sketch("Base", plane=Plane.XZ) as base_sketch:
        Rectangle2D(60, 40)
    base = base_sketch.extrude(depth, name="Center")
    with Sketch("Guide", plane=base.back) as guide:
        Rectangle2D(20, 10)
    body = base + guide.extrude(3)
    body = body + Box(10, 4, 10).move(x=-20, y=-depth - 2)
    with Sketch("Marks", plane=base.front) as marks:
        Circle2D(d=4).move(x=15)
    body = body - marks.extrude(2, dir=Direction.NEGATIVE)

    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert len(result.created_bodies) == 1
        assert len(result.created_sketches) == 3
        (initial,) = forge.measure()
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
    assert initial.volume_mm3 == pytest.approx(60 * 40 * 10 + 600 + 400 - 8 * math.pi)

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for value in (14, 10):
            changed = native_query(
                reopened, "parameters.change", {"name": "depth_mm", "expression": value}
            )
            assert changed["errors"] == []
            (observed,) = fresh.measure()
            assert observed.closed
            assert observed.volume_mm3 == pytest.approx(
                60 * 40 * value + 600 + 400 - 8 * math.pi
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
    native_case, native_query, plane, direction, low, high, axis, x_dir, y_dir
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

    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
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

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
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
