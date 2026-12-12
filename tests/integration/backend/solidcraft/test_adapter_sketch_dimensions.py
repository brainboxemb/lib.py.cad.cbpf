"""Measure driving dimensions through the neutral sketch and SolidCraft adapter."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import (
    ArcThroughSegmentIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
)
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_dimensions import (
    SketchAngleDimensionIR,
    SketchDimensionsIR,
    SketchLengthDimensionIR,
)
from cbpf.ir.sketch_reference import SketchReferenceIR
from cbpf.shared.geometry.plane import Plane


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-CIRCLE-EDIT")
@pytest.mark.parametrize("kind", ["radius", "diameter"])
def test_circle_driving_size_and_solid_edit(
    kind, native_case, native_session, native_query
):
    """Given: A numeric circle seed and explicit fixed center with independent size.
    When: Extrude, change the driving size, save and reopen the changed model.
    Then: The center, exact curve ID and independent cylinder volume are retained.
    """
    output, command = native_case(f"driving_circle_{kind}")
    factor = 1 if kind == "radius" else 2
    size = ParameterIR("size_mm", LiteralIR(7 * factor), "mm")
    sketch = SketchIR(
        "RelatedCircle",
        Plane.XY,
        (Circle2DIR(10, (3, 4)),),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("center", 0),),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), kind, size),),
        ),
    )
    model = ModelIR((ShapeIR(ExtrudeIR(sketch, 5)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        (identity,) = backend.execute(model).created_sketches
        curve = _circle(backend, native_query, identity, 7)
        changed = native_query(
            backend,
            "parameters.change",
            {
                "name": "size_mm",
                "expression": f"{9 * factor} mm",
            },
        )
        assert changed["errors"] == []
        assert _circle(backend, native_query, identity, 9) == curve
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _circle(backend, native_query, identity, 9) == curve


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-LINE-EDIT")
def test_line_length_and_heading_edits(native_case, native_session, native_query):
    """Given: A fixed start and two independent dimensions on a single open line.
    When: Edit length and heading through quadrants and reopen.
    Then: The end follows independent trigonometry, with the same line identity.
    """
    output, command = native_case("driving_line")
    length = ParameterIR("length_mm", LiteralIR(20), "mm")
    heading = ParameterIR("heading_deg", LiteralIR(-45), "deg")
    target = SketchReferenceIR("curve", member=0)
    sketch = SketchIR(
        "RelatedLine",
        Plane.XY,
        (),
        open_chain=OpenChainIR(((2, 3), (12, 3)), (LineSegmentIR("line"),)),
        dimensions=SketchDimensionsIR(
            (None,),
            (SketchReferenceIR("vertex", member=0),),
            (
                SketchLengthDimensionIR(target, "length", length),
                SketchAngleDimensionIR(target, "angle", heading),
            ),
        ),
    )
    path = output / "model.sc"
    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        curve = _line(backend, native_query, identity, 20, -45)
        for degrees in (135, 270, -135, 0, 90):
            result = native_query(
                backend,
                "parameters.change",
                {
                    "name": "heading_deg",
                    "expression": f"{degrees} deg",
                },
            )
            assert result["errors"] == []
            assert _line(backend, native_query, identity, 20, degrees) == curve
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "length_mm",
                "expression": "30 mm",
            },
        )
        assert result["errors"] == []
        assert _line(backend, native_query, identity, 30, 90) == curve
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _line(backend, native_query, identity, 30, 90) == curve


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-ARC-EDIT")
def test_related_arc_chord_edits(native_case, native_session, native_query):
    """Given: A closed two-curve circular segment, fixed start and chord heading.
    When: Edit its driving radius and sweep, including a major arc, and reopen.
    Then: The closed volume agrees with the circular segment formula and
          endpoint identity, chord direction and measured radius stay exact.
    """
    output, command = native_case("driving_arc")
    radius = ParameterIR("radius_mm", LiteralIR(10), "mm")
    sweep = ParameterIR("sweep_deg", LiteralIR(90), "deg")
    arc, chord = SketchReferenceIR("curve", 0, 0), SketchReferenceIR("curve", 0, 1)
    seed = ContourIR(
        (ContourVertexIR((10, 0), "a"), ContourVertexIR((0, 10), "b")),
        (
            ArcThroughSegmentIR("arc", (math.sqrt(50), math.sqrt(50))),
            LineSegmentIR("chord"),
        ),
    )
    sketch = SketchIR(
        "RelatedArc",
        Plane.XY,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(arc, "radius", radius),
                SketchAngleDimensionIR(arc, "sweep", sweep),
                SketchAngleDimensionIR(chord, "angle", -45),
            ),
        ),
    )
    path = output / "model.sc"
    model = ModelIR((ShapeIR(ExtrudeIR(sketch, 5)),))
    with native_session(output, command) as backend:
        (identity,) = backend.execute(model).created_sketches
        curves = _arc(backend, native_query, identity, 10, 90)
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "radius_mm",
                "expression": "14 mm",
            },
        )
        assert result["errors"] == []
        assert _arc(backend, native_query, identity, 14, 90) == curves
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "sweep_deg",
                "expression": "210 deg",
            },
        )
        assert result["errors"] == []
        assert _arc(backend, native_query, identity, 14, 210) == curves
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _arc(backend, native_query, identity, 14, 210) == curves


def _solved(backend, query, identity):
    observed = query(backend, "sketch.inspect", {"sketch": identity})
    assert observed["dof"] == 0
    assert observed["fully_constrained"] is True
    assert observed["failing"] == []
    return [curve for curve in observed["curves"] if not curve["construction"]]


def _circle(backend, query, identity, radius):
    (curve,) = _solved(backend, query, identity)
    assert curve["type"] == "circle"
    assert curve["center_at"] == pytest.approx((3, 4), abs=1e-6)
    assert curve["radius"] == pytest.approx(radius)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(5 * math.pi * radius**2)
    return curve["id"]


def _line(backend, query, identity, length, degrees):
    (curve,) = _solved(backend, query, identity)
    assert curve["type"] == "line"
    assert curve["start_at"] == pytest.approx((2, 3), abs=1e-6)
    theta = math.radians(degrees)
    assert curve["end_at"] == pytest.approx(
        (2 + length * math.cos(theta), 3 + length * math.sin(theta)), abs=1e-6
    )
    assert backend.measure() == ()
    return curve["id"]


def _arc(backend, query, identity, radius, degrees):
    curves = _solved(backend, query, identity)
    assert len(curves) == 2
    (arc,) = [curve for curve in curves if curve["type"] == "arc"]
    (chord,) = [curve for curve in curves if curve["type"] == "line"]
    assert arc["radius"] == pytest.approx(radius)
    theta = math.radians(degrees)
    distance = 2 * radius * math.sin(theta / 2)
    end = (10 - distance / math.sqrt(2), distance / math.sqrt(2))
    assert arc["start_at"] == pytest.approx((10, 0), abs=1e-6)
    assert arc["end_at"] == pytest.approx(end, abs=1e-6)
    assert chord["start_at"] == pytest.approx(end, abs=1e-6)
    assert chord["end_at"] == pytest.approx((10, 0), abs=1e-6)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        5 * radius**2 * (theta - math.sin(theta)) / 2
    )
    return (arc["id"], chord["id"])
