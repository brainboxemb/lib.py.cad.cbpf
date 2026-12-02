"""Native named picks against independent geometry evidence."""

import math

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    ArcTo,
    Close,
    Direction,
    Edges,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Polygon2D,
    Sketch,
    Start,
)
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


@pytest.mark.parametrize("kind", ["arc", "rounded", "trimmed"])
def test_profile_survives_native_curve_geometry(kind):
    output, command = _runtime("named_profile_" + kind)
    if kind == "arc":
        body = Path2D(
            [
                Start(0, 0),
                LineTo(20, 0, name="base"),
                ArcTo(end=(0, 0), through=(10, 10), name="curve"),
                Close(),
            ]
        ).extrude(15)
        names = ("curve",)
    else:
        body = Polygon2D(
            [
                ("a", (0, 0, 3) if kind == "rounded" else (0, 0)),
                ("b", (60, 0)),
                ("c", (60, 40)),
                ("d", (0, 40)),
            ]
        ).extrude(15)
        if kind == "trimmed":
            body = body.fillet(3, edges=Edges.from_vertices("a"))
        names = ("fillet_a",) if kind == "rounded" else ("a",)
    model = body.chamfer(1, edges=Edges.from_profile(*names))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed and actual.volume_mm3 > 0
        forge.save(output / "model.sc")


def test_public_named_edge_reopens_and_follows_width():
    output, command = _runtime("named_public_edit")
    width = Parameter("width_mm", 60)
    profile = Polygon2D(
        [("a", (0, 0)), ("b", (width, 0)), ("c", (width, 40)), ("d", (0, 40))]
    )
    model = profile.extrude(15)
    model = model.fillet(2, edges=Edges.from_vertices("b"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert changed["errors"] == []
        (actual,) = fresh.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(
            (80 * 40 - 4 * (1 - math.pi / 4)) * 15
        )
        fresh.save(output / "edited.sc")
