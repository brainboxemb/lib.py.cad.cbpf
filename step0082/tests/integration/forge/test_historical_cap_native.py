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
    base = base_sketch.extrude(depth)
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
