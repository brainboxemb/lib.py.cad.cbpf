"""Native named picks against independent geometry evidence."""

import math

import pytest
from test_parameters_native import _runtime

from forge import Direction, Edges, Plane, Polygon2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("plane", [Plane.XY, Plane.XZ])
@pytest.mark.parametrize("kind", ["vertex", "profile"])
def test_named_edges(plane, kind):
    output, command = _runtime(f"named_{plane.value}_{kind}")
    with Sketch(plane=plane) as sketch:
        Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))])
    body = sketch.extrude(15, dir=Direction.BOTH)
    if kind == "vertex":
        model = body.fillet(2, edges=Edges.from_vertices(body.vertices["b"]))
        removed = 15 * 4 * (1 - math.pi / 4)
    else:
        model = body.chamfer(1, edges=Edges.from_profile("a", sides="both"))
        removed = 60
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(60 * 40 * 15 - removed)
        forge.save(output / "model.sc")


def test_consumer_corner_bracket_named_chain():
    output, command = _runtime("named_corner_bracket")
    with Sketch(plane=Plane.XZ) as sketch:
        Polygon2D(
            [
                ("inside", (0, 0)),
                ("tip", (60, 0)),
                ("o_tip", (60, -12)),
                ("o_top", (-12, -12)),
                ("o_back", (-12, 60)),
                ("v_tip", (0, 60)),
            ]
        )
    body = sketch.extrude(24, dir=Direction.BOTH)
    body = body.fillet(4, edges=Edges.from_vertices("inside"))
    model = body.chamfer(1, edges=Edges.from_profile("o_*"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.minimum == pytest.approx((-12, -12, -60))
        assert actual.maximum == pytest.approx((60, 12, 12))
        forge.save(output / "model.sc")
