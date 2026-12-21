"""Measure driving dimensions through the neutral sketch and SolidCraft adapter."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
)
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sheet_metal import SheetContourFlangeIR, SheetRuleIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_dimensions import (
    SketchAngleDimensionIR,
    SketchCoordinateDimensionIR,
    SketchDimensionsIR,
    SketchGeometricConstraintIR,
    SketchLengthDimensionIR,
)
from cbpf.ir.sketch_reference import (
    ProjectedCurveReferenceIR,
    SketchProjectionIR,
    SketchReferenceIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-CIRCLE-EDIT")
@pytest.mark.parametrize("kind", ["radius", "diameter"])
@pytest.mark.parametrize("center", [(3, 4), (0, 0)])
def test_circle_driving_size_and_solid_edit(
    kind, center, native_case, native_session, native_query
):
    """Given: A numeric circle seed and explicit fixed center with independent size.
    When: Extrude, change the driving size, save and reopen the changed model.
    Then: The center, exact curve ID and independent cylinder volume are retained.
    """
    output, command = native_case(f"driving_circle_{kind}_{center[0]}_{center[1]}")
    factor = 1 if kind == "radius" else 2
    size = ParameterIR("size_mm", LiteralIR(7 * factor), "mm")
    sketch = SketchIR(
        "RelatedCircle",
        Plane.XY,
        (Circle2DIR(10, center),),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("center", 0),),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), kind, size),),
        ),
    )
    model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        (identity,) = backend.execute(model).created_sketches
        curve = _circle(backend, native_query, identity, 7, center)
        changed = native_query(
            backend,
            "parameters.change",
            {
                "name": "size_mm",
                "expression": f"{9 * factor} mm",
            },
        )
        assert changed["errors"] == []
        assert _circle(backend, native_query, identity, 9, center) == curve
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _circle(backend, native_query, identity, 9, center) == curve


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-LINE-EDIT")
@pytest.mark.parametrize("start", [(2, 3), (0, 0)])
def test_line_length_and_heading_edits(
    start, native_case, native_session, native_query
):
    """Given: A fixed start and two independent dimensions on a single open line.
    When: Edit length and heading through quadrants and reopen.
    Then: The end follows independent trigonometry, with the same line identity.
    """
    output, command = native_case(f"driving_line_{start[0]}_{start[1]}")
    length = ParameterIR("length_mm", LiteralIR(20), "mm")
    heading = ParameterIR("heading_deg", LiteralIR(-45), "deg")
    target = SketchReferenceIR("curve", 0, 0)
    sketch = SketchIR(
        "RelatedLine",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR(start),
                    PathVertexIR((start[0] + 10, start[1])),
                ),
                (LineSegmentIR("line"),),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(target, "length", length),
                SketchAngleDimensionIR(target, "angle", heading),
            ),
        ),
    )
    path = output / "model.sc"
    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        curve = _line(backend, native_query, identity, 20, -45, start)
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
            assert _line(backend, native_query, identity, 20, degrees, start) == curve
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "length_mm",
                "expression": "30 mm",
            },
        )
        assert result["errors"] == []
        assert _line(backend, native_query, identity, 30, 90, start) == curve
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _line(backend, native_query, identity, 30, 90, start) == curve


@pytest.mark.verifies("VER-SKDIM-EDIT", id="TEST-SKDIM-ARC-EDIT")
@pytest.mark.parametrize("orientation", [1, -1])
def test_related_arc_chord_edits(
    orientation, native_case, native_session, native_query
):
    """Given: A closed two-curve circular segment, fixed start and chord heading.
    When: Edit its driving radius and sweep, including a major arc, and reopen.
    Then: The closed volume agrees with the circular segment formula and
          endpoint identity, chord direction and measured radius stay exact.
    """
    output, command = native_case(f"driving_arc_{orientation}")
    radius = ParameterIR("radius_mm", LiteralIR(10), "mm")
    sweep = ParameterIR("sweep_deg", LiteralIR(orientation * 90), "deg")
    arc, chord = SketchReferenceIR("curve", 0, 0), SketchReferenceIR("curve", 0, 1)
    seed = PathIR(
        (
            PathVertexIR((10, 0), "a"),
            PathVertexIR((0, orientation * 10), "b"),
        ),
        (
            ArcThroughSegmentIR("arc", (math.sqrt(50), orientation * math.sqrt(50))),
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
                SketchAngleDimensionIR(chord, "angle", -45 * orientation),
            ),
        ),
    )
    path = output / "model.sc"
    model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
    with native_session(output, command) as backend:
        (identity,) = backend.execute(model).created_sketches
        curves = _arc(backend, native_query, identity, 10, orientation * 90)
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "radius_mm",
                "expression": "14 mm",
            },
        )
        assert result["errors"] == []
        assert _arc(backend, native_query, identity, 14, orientation * 90) == curves
        result = native_query(
            backend,
            "parameters.change",
            {
                "name": "sweep_deg",
                "expression": f"{orientation * 210} deg",
            },
        )
        assert result["errors"] == []
        assert _arc(backend, native_query, identity, 14, orientation * 210) == curves
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _arc(backend, native_query, identity, 14, orientation * 210) == curves


def _solved(backend, query, identity):
    observed = query(backend, "sketch.inspect", {"sketch": identity})
    assert observed["dof"] == 0
    assert observed["fully_constrained"] is True
    assert observed["failing"] == []
    return [curve for curve in observed["curves"] if not curve["construction"]]


def _circle(backend, query, identity, radius, center):
    (curve,) = _solved(backend, query, identity)
    assert curve["type"] == "circle"
    assert curve["center_at"] == pytest.approx(center, abs=1e-6)
    assert curve["radius"] == pytest.approx(radius)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(5 * math.pi * radius**2)
    return curve["id"]


def _line(backend, query, identity, length, degrees, start):
    (curve,) = _solved(backend, query, identity)
    assert curve["type"] == "line"
    assert curve["start_at"] == pytest.approx(start, abs=1e-6)
    theta = math.radians(degrees)
    assert curve["end_at"] == pytest.approx(
        (start[0] + length * math.cos(theta), start[1] + length * math.sin(theta)),
        abs=1e-6,
    )
    assert backend.measure() == ()
    return curve["id"]


def _arc(backend, query, identity, radius, degrees):
    curves = _solved(backend, query, identity)
    assert len(curves) == 2
    (arc,) = [curve for curve in curves if curve["type"] == "arc"]
    (chord,) = [curve for curve in curves if curve["type"] == "line"]
    assert arc["radius"] == pytest.approx(radius)
    theta = math.radians(abs(degrees))
    distance = 2 * radius * math.sin(theta / 2)
    end = (
        10 - distance / math.sqrt(2),
        math.copysign(distance / math.sqrt(2), degrees),
    )
    # The directed chord checks authored endpoint roles independently of
    # SolidCraft's counterclockwise geometric arc inspection order.
    assert chord["start_at"] == pytest.approx(end, abs=1e-6)
    assert chord["end_at"] == pytest.approx((10, 0), abs=1e-6)
    native_start, native_end = ((10, 0), end) if degrees > 0 else (end, (10, 0))
    assert arc["start_at"] == pytest.approx(native_start, abs=1e-6)
    assert arc["end_at"] == pytest.approx(native_end, abs=1e-6)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        5 * radius**2 * (theta - math.sin(theta)) / 2
    )
    return (arc["id"], chord["id"])


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-LINES")
def test_geometric_line_relations(native_case, native_session, native_query):
    """Given: A skewed three-line seed with explicit direction and size relations.
    When: Solve, change the first length, save and reopen.
    Then: The exact line identities, lengths and oriented endpoints remain correct.
    """
    output, command = native_case("geometric_lines")
    a, b, c = (SketchReferenceIR("curve", 0, i) for i in range(3))
    chain = PathIR(
        (
            PathVertexIR((1, 1)),
            PathVertexIR((11, 2)),
            PathVertexIR((12, 16)),
            PathVertexIR((31, 17)),
        ),
        (LineSegmentIR("a"), LineSegmentIR("b"), LineSegmentIR("c")),
        closed=False,
    )
    size = ParameterIR("length_mm", LiteralIR(10), "mm")
    sketch = SketchIR(
        "RelatedLines",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (
                SketchLengthDimensionIR(a, "length", size),
                SketchLengthDimensionIR(b, "length", 15),
                SketchLengthDimensionIR(c, "length", 20),
            ),
            (
                SketchGeometricConstraintIR(
                    "coincident",
                    (
                        SketchReferenceIR("vertex", 0, 0),
                        SketchReferenceIR("origin"),
                    ),
                ),
                SketchGeometricConstraintIR("horizontal", (a,)),
                SketchGeometricConstraintIR("perpendicular", (a, b)),
                SketchGeometricConstraintIR("parallel", (a, c)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, length):
        curves = _solved(backend, native_query, identity)
        assert len(curves) == 3
        points = ((0, 0), (length, 0), (length, 15), (length + 20, 15))
        for curve, start, end in zip(curves, points[:-1], points[1:], strict=True):
            assert curve["type"] == "line"
            assert curve["start_at"] == pytest.approx(start, abs=1e-6)
            assert curve["end_at"] == pytest.approx(end, abs=1e-6)
        return tuple(curve["id"] for curve in curves)

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10)
        result = native_query(
            backend, "parameters.change", {"name": "length_mm", "expression": "12 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 12) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-ROUND")
def test_geometric_equal_circles(native_case, native_session, native_query):
    """Given: Two distinct fixed centers and only one driving circular size.
    When: Apply equality, change the radius, save and reopen.
    Then: Both radii follow the parameter and both centers remain fixed.
    """
    output, command = native_case("geometric_equal_circles")
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    radius = ParameterIR("radius_mm", LiteralIR(5), "mm")
    sketch = SketchIR(
        "EqualCircles",
        Plane.XY,
        (Circle2DIR(10), Circle2DIR(12, (30, 0))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)),
            (SketchLengthDimensionIR(a, "radius", radius),),
            (SketchGeometricConstraintIR("equal", (a, b)),),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, size):
        curves = _solved(backend, native_query, identity)
        assert len(curves) == 2
        for curve, center in zip(curves, ((0, 0), (30, 0)), strict=True):
            assert curve["type"] == "circle"
            assert curve["center_at"] == pytest.approx(center, abs=1e-6)
            assert curve["radius"] == pytest.approx(size)
        return tuple(curve["id"] for curve in curves)

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 5)
        result = native_query(
            backend, "parameters.change", {"name": "radius_mm", "expression": "7 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 7) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 7) == ids


@pytest.mark.parametrize("mode", ["horizontal", "vertical"])
@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-POINT-ALIGNMENT")
def test_geometric_point_alignment(mode, native_case, native_session, native_query):
    """Given: A two-line chain with a point aligned to the fixed start.
    When: Edit the first length while retaining the second.
    Then: The final point stays aligned but not coincident with the start.
    """
    output, command = native_case(f"geometric_point_{mode}")
    a, b = (SketchReferenceIR("curve", 0, i) for i in range(2))
    start = SketchReferenceIR("vertex", 0, 0)
    end = SketchReferenceIR("vertex", 0, 2)
    first_mode = "horizontal" if mode == "vertical" else "vertical"

    def orient(point):
        return point if mode == "vertical" else point[::-1]

    chain = PathIR(
        tuple(
            PathVertexIR(point)
            for point in tuple(orient(point) for point in ((0, 0), (10, 0.3), (0.4, 8)))
        ),
        (LineSegmentIR("a"), LineSegmentIR("b")),
        closed=False,
    )
    size = ParameterIR("length_mm", LiteralIR(10), "mm")
    sketch = SketchIR(
        "AlignedPoints",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (start,),
            (
                SketchLengthDimensionIR(a, "length", size),
                SketchLengthDimensionIR(b, "length", 13),
            ),
            (
                SketchGeometricConstraintIR(first_mode, (a,)),
                SketchGeometricConstraintIR(mode, (start, end)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, length):
        first, second = _solved(backend, native_query, identity)
        expected = orient((0, math.sqrt(13**2 - length**2)))
        assert first["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert first["end_at"] == pytest.approx(orient((length, 0)), abs=1e-6)
        assert second["start_at"] == pytest.approx(orient((length, 0)), abs=1e-6)
        assert second["end_at"] == pytest.approx(expected, abs=1e-6)
        return first["id"], second["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10)
        result = native_query(
            backend, "parameters.change", {"name": "length_mm", "expression": "12 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 12) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-EQUAL-LINES")
def test_geometric_equal_lines(native_case, native_session, native_query):
    """Given: Two connected perpendicular lines with only one driving length.
    When: Edit the length after adding equality.
    Then: Both lengths follow without losing their direction or identity.
    """
    output, command = native_case("geometric_equal_lines")
    a, b = (SketchReferenceIR("curve", 0, i) for i in range(2))
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((10, 0.2)),
            PathVertexIR((10.3, 11)),
        ),
        (LineSegmentIR("a"), LineSegmentIR("b")),
        closed=False,
    )
    size = ParameterIR("length_mm", LiteralIR(10), "mm")
    sketch = SketchIR(
        "EqualLines",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (SketchLengthDimensionIR(a, "length", size),),
            (
                SketchGeometricConstraintIR("horizontal", (a,)),
                SketchGeometricConstraintIR("perpendicular", (a, b)),
                SketchGeometricConstraintIR("equal", (a, b)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, length):
        first, second = _solved(backend, native_query, identity)
        assert first["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert first["end_at"] == pytest.approx((length, 0), abs=1e-6)
        assert second["start_at"] == pytest.approx((length, 0), abs=1e-6)
        assert second["end_at"] == pytest.approx((length, length), abs=1e-6)
        return first["id"], second["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10)
        result = native_query(
            backend, "parameters.change", {"name": "length_mm", "expression": "14 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 14) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 14) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-ARC-CENTER")
def test_geometric_arc_center_alignment(native_case, native_session, native_query):
    """Given: An anchored apex, driving radius and sweep, and vertical center alignment.
    When: Change radius and reopen the closed extruded section.
    Then: The center stays on the vertical axis, not at the origin.
    """
    output, command = native_case("geometric_arc_center")
    radius = ParameterIR("radius_mm", LiteralIR(130), "mm")
    arc = SketchReferenceIR("curve", 0, 0)
    seed = PathIR(
        (PathVertexIR((0, 35), "a"), PathVertexIR((130, -95), "b")),
        (ArcThroughSegmentIR("arc", (92, -3)), LineSegmentIR("chord")),
    )
    sketch = SketchIR(
        "AlignedArc",
        Plane.XY,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(arc, "radius", radius),
                SketchAngleDimensionIR(arc, "sweep", -90),
            ),
            (
                SketchGeometricConstraintIR(
                    "vertical",
                    (SketchReferenceIR("center", 0, 0), SketchReferenceIR("origin")),
                ),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, size):
        curves = _solved(backend, native_query, identity)
        (curve,) = [item for item in curves if item["type"] == "arc"]
        (chord,) = [item for item in curves if item["type"] == "line"]
        assert curve["center_at"] == pytest.approx((0, 35 - size), abs=1e-6)
        assert curve["radius"] == pytest.approx(size)
        assert chord["start_at"] == pytest.approx((size, 35 - size), abs=1e-6)
        assert chord["end_at"] == pytest.approx((0, 35), abs=1e-6)
        assert curve["end_at"] == pytest.approx((0, 35), abs=1e-6)
        assert curve["start_at"] == pytest.approx((size, 35 - size), abs=1e-6)
        (body,) = backend.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(5 * size**2 * (math.pi / 2 - 1) / 2)
        return curve["id"], chord["id"]

    with native_session(output, command) as backend:
        model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
        (identity,) = backend.execute(model).created_sketches
        ids = check(backend, identity, 130)
        result = native_query(
            backend, "parameters.change", {"name": "radius_mm", "expression": "100 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 100) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 100) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-RECTANGLE")
def test_geometric_rectangle_extrusion(native_case, native_session, native_query):
    """Given: A skewed four-line closed contour with two driving dimensions.
    When: Solve orthogonal sides, edit width and height and reopen.
    Then: The rectangle and independently calculated volume follow both sizes.
    """
    output, command = native_case("geometric_rectangle")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
    seed = PathIR(
        tuple(
            PathVertexIR(point, name)
            for point, name in zip(
                ((0, 0), (10, 0.2), (10.3, 15), (-0.2, 14.8)),
                ("a", "b", "c", "d"),
                strict=True,
            )
        ),
        tuple(LineSegmentIR(name) for name in ("bottom", "right", "top", "left")),
    )
    width = ParameterIR("width_mm", LiteralIR(10), "mm")
    height = ParameterIR("height_mm", LiteralIR(15), "mm")
    sketch = SketchIR(
        "RelatedRectangle",
        Plane.XY,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(refs[0], "length", width),
                SketchLengthDimensionIR(refs[1], "length", height),
            ),
            tuple(
                SketchGeometricConstraintIR(
                    "horizontal" if i % 2 == 0 else "vertical", (ref,)
                )
                for i, ref in enumerate(refs)
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, w, h):
        curves = _solved(backend, native_query, identity)
        assert len(curves) == 4
        points = ((0, 0), (w, 0), (w, h), (0, h), (0, 0))
        for curve, start, end in zip(curves, points[:-1], points[1:], strict=True):
            assert curve["type"] == "line"
            assert curve["start_at"] == pytest.approx(start, abs=1e-6)
            assert curve["end_at"] == pytest.approx(end, abs=1e-6)
        (body,) = backend.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(w * h * 5)
        return tuple(curve["id"] for curve in curves)

    with native_session(output, command) as backend:
        model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
        (identity,) = backend.execute(model).created_sketches
        ids = check(backend, identity, 10, 15)
        for name, value in (("width_mm", 12), ("height_mm", 17)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 12, 17) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12, 17) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-COINCIDENT-CENTERS")
def test_geometric_coincident_centers(native_case, native_session, native_query):
    """Given: Two round sources with independent sizes and one fixed center.
    When: Constrain the other center to the fixed center and edit its radius.
    Then: Both centers coincide, both curve identities and separate sizes survive.
    """
    output, command = native_case("geometric_coincident_centers")
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    first, second = SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)
    radius = ParameterIR("outer_mm", LiteralIR(10), "mm")
    sketch = SketchIR(
        "CoincidentCenters",
        Plane.XY,
        (Circle2DIR(10, (3, 4)), Circle2DIR(20, (4, 5))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (first,),
            (
                SketchLengthDimensionIR(a, "radius", 5),
                SketchLengthDimensionIR(b, "radius", radius),
            ),
            (SketchGeometricConstraintIR("coincident", (first, second)),),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, size):
        curves = _solved(backend, native_query, identity)
        assert len(curves) == 2
        for curve, expected in zip(curves, (5, size), strict=True):
            assert curve["type"] == "circle"
            assert curve["center_at"] == pytest.approx((3, 4), abs=1e-6)
            assert curve["radius"] == pytest.approx(expected)
        return tuple(curve["id"] for curve in curves)

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10)
        result = native_query(
            backend, "parameters.change", {"name": "outer_mm", "expression": "12 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 12) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-GEOMETRIC-ONLY")
def test_geometric_only_chain(native_case, native_session, native_query):
    """Given: A two-line chain with fixed outer endpoints but no dimensions.
    When: Apply horizontal and vertical direction relationships.
    Then: The shared corner is solved independently and retained after reopen.
    """
    output, command = native_case("geometric_only_chain")
    a, b = (SketchReferenceIR("curve", 0, i) for i in range(2))
    sketch = SketchIR(
        "GeometricOnly",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((9, 0.3)),
                    PathVertexIR((10, 10)),
                ),
                (LineSegmentIR("a"), LineSegmentIR("b")),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (
                SketchReferenceIR("vertex", 0, 0),
                SketchReferenceIR("vertex", 0, 2),
            ),
            (),
            (
                SketchGeometricConstraintIR("horizontal", (a,)),
                SketchGeometricConstraintIR("vertical", (b,)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity):
        first, second = _solved(backend, native_query, identity)
        assert first["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert first["end_at"] == pytest.approx((10, 0), abs=1e-6)
        assert second["start_at"] == pytest.approx((10, 0), abs=1e-6)
        assert second["end_at"] == pytest.approx((10, 10), abs=1e-6)
        return first["id"], second["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity)
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity) == ids


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-CONFLICT")
def test_geometric_equal_conflicting_radii_refused(native_case, native_session):
    """Given: Equal circles with contradictory independent driving radii.
    When: Build a model from the related sketch.
    Then: Reject the conflicting model rather than silently replacing a size.
    """
    output, command = native_case("geometric_conflicting_radii")
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    sketch = SketchIR(
        "ConflictingRadii",
        Plane.XY,
        (Circle2DIR(10), Circle2DIR(12, (30, 0))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)),
            (
                SketchLengthDimensionIR(a, "radius", 5),
                SketchLengthDimensionIR(b, "radius", 7),
            ),
            (SketchGeometricConstraintIR("equal", (a, b)),),
        ),
    )
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError):
            backend.execute(ModelIR((sketch,)))


@pytest.mark.verifies("VER-SKREL-EDIT", id="TEST-SKREL-POINT-MERGE-REFUSED")
def test_unqualified_point_merge_refused(native_case, native_session):
    """Given: Independent unanchored circle centers eligible for point merging.
    When: Apply a coincidence relationship before locating the shared center.
    Then: Refuse the unqualified point-merge reply, not accept a missing constraint.
    """
    output, command = native_case("geometric_unqualified_merge")
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    first, second = SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)
    sketch = SketchIR(
        "UnqualifiedMerge",
        Plane.XY,
        (Circle2DIR(10, (3, 4)), Circle2DIR(20, (4, 5))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (),
            (
                SketchLengthDimensionIR(a, "radius", 5),
                SketchLengthDimensionIR(b, "radius", 10),
            ),
            (
                SketchGeometricConstraintIR("coincident", (first, second)),
                SketchGeometricConstraintIR(
                    "coincident", (first, SketchReferenceIR("origin"))
                ),
            ),
        ),
    )
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError, match="Invalid new geometric constraint"):
            backend.execute(ModelIR((sketch,)))


@pytest.mark.verifies("VER-SKCOORD-EDIT", id="TEST-SKCOORD-LINE")
def test_driving_point_coordinates(native_case, native_session, native_query):
    """Given: An anchored chain with a horizontal first line and driven endpoint.
    When: Edit the second endpoint X and Y independently and reopen.
    Then: Both coordinates and the original line length remain exact.
    """
    output, command = native_case("driving_coordinates")
    first = SketchReferenceIR("curve", 0, 0)
    end = SketchReferenceIR("vertex", 0, 2)
    x = ParameterIR("end_x", LiteralIR(12), "mm")
    y = ParameterIR("end_y", LiteralIR(8), "mm")
    sketch = SketchIR(
        "DrivingCoordinates",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((4.8, 0.3)),
                    PathVertexIR((11, 7)),
                ),
                (LineSegmentIR("first"), LineSegmentIR("second")),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(first, "length", 5),
                SketchCoordinateDimensionIR(end, "x", x),
                SketchCoordinateDimensionIR(end, "y", y),
            ),
            (SketchGeometricConstraintIR("horizontal", (first,)),),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, px, py):
        a, b = _solved(backend, native_query, identity)
        assert a["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert a["end_at"] == pytest.approx((5, 0), abs=1e-6)
        assert b["start_at"] == pytest.approx((5, 0), abs=1e-6)
        assert b["end_at"] == pytest.approx((px, py), abs=1e-6)
        return a["id"], b["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 12, 8)
        result = native_query(
            backend, "parameters.change", {"name": "end_x", "expression": "14 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 14, 8) == ids
        result = native_query(
            backend, "parameters.change", {"name": "end_y", "expression": "6 mm"}
        )
        assert result["errors"] == []
        assert check(backend, identity, 14, 6) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 14, 6) == ids


def _crown_model(
    stem_value=14, head_value=22, height_value=35, wall_value=16, radius_value=130
):
    a = ParameterIR("stem_mm", LiteralIR(stem_value), "mm")
    b = ParameterIR("head_mm", LiteralIR(head_value), "mm")
    height = ParameterIR("height_mm", LiteralIR(height_value), "mm")
    wall = ParameterIR("wall_mm", LiteralIR(wall_value), "mm")
    radius = ParameterIR("crown_mm", LiteralIR(radius_value), "mm")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(6))
    vertices = tuple(
        PathVertexIR(point, name)
        for point, name in zip(
            ((0, 0), (14, 0), (14, 17), (22, 17), (22, 33), (0, 35)),
            ("a", "b", "c", "d", "e", "f"),
            strict=True,
        )
    )
    seed = PathIR(
        vertices,
        (
            LineSegmentIR("bottom"),
            LineSegmentIR("stem"),
            LineSegmentIR("shoulder"),
            LineSegmentIR("wall"),
            ArcThroughSegmentIR("crown", (11, 34.5)),
            LineSegmentIR("axis"),
        ),
    )
    sketch = SketchIR(
        "RelatedCrown",
        Plane.XZ,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (
                SketchLengthDimensionIR(refs[0], "length", a),
                SketchCoordinateDimensionIR(SketchReferenceIR("vertex", 0, 4), "x", b),
                SketchLengthDimensionIR(refs[3], "length", wall),
                SketchLengthDimensionIR(refs[5], "length", height),
                SketchLengthDimensionIR(refs[4], "radius", radius),
            ),
            (
                SketchGeometricConstraintIR(
                    "coincident",
                    (
                        SketchReferenceIR("vertex", 0, 0),
                        SketchReferenceIR("origin"),
                    ),
                ),
                SketchGeometricConstraintIR("horizontal", (refs[0],)),
                SketchGeometricConstraintIR("vertical", (refs[1],)),
                SketchGeometricConstraintIR("horizontal", (refs[2],)),
                SketchGeometricConstraintIR("vertical", (refs[3],)),
                SketchGeometricConstraintIR("vertical", (refs[5],)),
                SketchGeometricConstraintIR(
                    "vertical",
                    (
                        SketchReferenceIR("center", 0, 4),
                        SketchReferenceIR("origin"),
                    ),
                ),
            ),
        ),
    )
    axis = AxisLineIR((0, 0, 0), (0, 0, 1))
    return ModelIR((Shape3DIR(RevolveIR(sketch, axis)),))


def _crown(backend, query, identity, a, b, height, wall, radius, *, body=None):
    curves = _solved(backend, query, identity)
    assert len(curves) == 6
    sag = b**2 / (radius + math.sqrt(radius**2 - b**2))
    rim = height - sag
    shoulder = rim - wall
    points = ((0, 0), (a, 0), (a, shoulder), (b, shoulder), (b, rim), (0, height))
    for i, curve in enumerate(curves):
        start, end = points[i], points[(i + 1) % 6]
        assert curve["start_at"] == pytest.approx(start, abs=1e-4)
        assert curve["end_at"] == pytest.approx(end, abs=1e-4)
        if i == 4:
            assert curve["type"] == "arc"
            assert curve["radius"] == pytest.approx(radius, abs=1e-4)
            assert curve["center_at"] == pytest.approx((0, height - radius), abs=1e-4)
        else:
            assert curve["type"] == "line"
    if body is None:
        (body,) = backend.measure()
    assert body.closed
    volume = math.pi * (a**2 * shoulder + b**2 * wall + sag**2 * (radius - sag / 3))
    assert body.volume_mm3 == pytest.approx(volume, rel=0, abs=0.05)
    return tuple(curve["id"] for curve in curves)


@pytest.mark.verifies("VER-SKCOORD-EDIT", id="TEST-SKCOORD-CROWN")
def test_related_crown_revolve(native_case, native_session, native_query):
    """Given: A stepped numeric seed section with five independent driving sizes.
    When: Solve and revolve, edit sizes independently and together, then reopen.
    Then: The exact crown and solid agree with independent analytic geometry.
    """
    output, command = native_case("related_crown")
    path = output / "model.sc"
    names = ("stem_mm", "head_mm", "height_mm", "wall_mm", "crown_mm")
    nominal = (14, 22, 35, 16, 130)
    edited = (12, 24, 36, 17, 100)
    sizes = list(nominal)

    def edit(backend, index, value):
        result = native_query(
            backend,
            "parameters.change",
            {"name": names[index], "expression": f"{value} mm"},
        )
        assert result["errors"] == []
        sizes[index] = value

    with native_session(output, command) as backend:
        (identity,) = backend.execute(_crown_model()).created_sketches
        ids = _crown(backend, native_query, identity, *nominal)
        # Each dimension must be independently editable from nominal.
        for index in (4, 1, 2, 3, 0):
            edit(backend, index, edited[index])
            assert _crown(backend, native_query, identity, *sizes) == ids
            edit(backend, index, nominal[index])
            assert _crown(backend, native_query, identity, *nominal) == ids
        for index in (4, 1, 2, 3, 0):
            edit(backend, index, edited[index])
        assert _crown(backend, native_query, identity, *edited) == ids
        backend.save(path)
    restored = output / "restored.sc"
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert _crown(backend, native_query, identity, *edited) == ids
        for index in (0, 3, 2, 1, 4):
            edit(backend, index, nominal[index])
        assert _crown(backend, native_query, identity, *nominal) == ids
        backend.save(restored)
    with native_session(output, command, "restored-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(restored)})
        assert _crown(backend, native_query, identity, *nominal) == ids
    # Fresh construction must not depend on the previously solved history.
    with native_session(output, command, "fresh-session.json") as backend:
        (fresh,) = backend.execute(_crown_model(*edited)).created_sketches
        _crown(backend, native_query, fresh, *edited)


@pytest.mark.verifies("VER-SKCOORD-EDIT", id="TEST-SKCOORD-CROWN-IMPOSSIBLE")
def test_impossible_crown_is_refused(native_case, native_session):
    """Given: A crown radius smaller than its independently driven radial coordinate.
    When: Build the related revolved section.
    Then: Refuse the incompatible geometry rather than substitute a radius.
    """
    output, command = native_case("impossible_crown")
    with native_session(output, command) as backend:
        with pytest.raises(ForgeError):
            backend.execute(_crown_model(radius_value=20))


@pytest.mark.verifies("VER-SKARC-EDIT", id="TEST-SKARC-LINE-TANGENT")
def test_connected_line_arc_tangents(native_case, native_session, native_query):
    """Given: A rounded-end section with two explicit line/arc tangent joints.
    When: Change radius and length and reopen the extruded solid.
    Then: The shared endpoints and independent rounded-end volume agree.
    """
    output, command = native_case("related_tangent_end")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
    length = ParameterIR("length_mm", LiteralIR(10), "mm")
    radius = ParameterIR("radius_mm", LiteralIR(5), "mm")
    seed = PathIR(
        tuple(
            PathVertexIR(point, name)
            for point, name in zip(
                ((0, 0), (10, 0.2), (10.3, 10), (0.1, 10.2)),
                ("a", "b", "c", "d"),
                strict=True,
            )
        ),
        (
            LineSegmentIR("bottom"),
            ArcThroughSegmentIR("arc", (15.1, 5)),
            LineSegmentIR("top"),
            LineSegmentIR("axis"),
        ),
    )
    sketch = SketchIR(
        "TangentEnd",
        Plane.XY,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(refs[0], "length", length),
                SketchLengthDimensionIR(refs[1], "radius", radius),
            ),
            (
                SketchGeometricConstraintIR("horizontal", (refs[0],)),
                SketchGeometricConstraintIR("horizontal", (refs[2],)),
                SketchGeometricConstraintIR("vertical", (refs[3],)),
                SketchGeometricConstraintIR("tangent", (refs[0], refs[1])),
                SketchGeometricConstraintIR("tangent", (refs[1], refs[2])),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, length, radius):
        bottom, arc, top, closing = _solved(backend, native_query, identity)
        points = ((0, 0), (length, 0), (length, 2 * radius), (0, 2 * radius))
        for curve, start, end in zip(
            (bottom, arc, top, closing),
            points,
            (*points[1:], points[0]),
            strict=True,
        ):
            assert curve["start_at"] == pytest.approx(start, abs=1e-6)
            assert curve["end_at"] == pytest.approx(end, abs=1e-6)
        assert arc["type"] == "arc"
        assert arc["center_at"] == pytest.approx((length, radius), abs=1e-6)
        assert arc["radius"] == pytest.approx(radius)
        assert bottom["end"] == arc["start"]
        assert arc["end"] == top["start"]
        (body,) = backend.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            5 * (2 * radius * length + math.pi * radius**2 / 2)
        )
        return tuple(curve["id"] for curve in (bottom, arc, top, closing))

    with native_session(output, command) as backend:
        model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
        (identity,) = backend.execute(model).created_sketches
        ids = check(backend, identity, 10, 5)
        for name, value in (("radius_mm", 7), ("length_mm", 12)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 12, 7) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12, 7) == ids


@pytest.mark.verifies("VER-SKARC-EDIT", id="TEST-SKARC-ARC-TANGENT")
def test_connected_opposite_curvature_arcs(native_case, native_session, native_query):
    """Given: Two connected arcs of opposite curvature and independent radii.
    When: Solve their common tangent and change both radii.
    Then: Their directed joint and independent closed solid volume survive reopen.
    """
    output, command = native_case("related_two_tangent_arcs")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
    c1, c2 = SketchReferenceIR("center", 0, 0), SketchReferenceIR("center", 0, 1)
    radius1 = ParameterIR("r1_mm", LiteralIR(10), "mm")
    radius2 = ParameterIR("r2_mm", LiteralIR(6), "mm")
    seed = PathIR(
        tuple(
            PathVertexIR(point, name)
            for point, name in zip(
                ((0, 0), (10, 10), (16, 16), (16, 0)),
                ("a", "b", "c", "d"),
                strict=True,
            )
        ),
        (
            ArcThroughSegmentIR("first", (7.2, 2.9)),
            ArcThroughSegmentIR("second", (11.8, 14.2)),
            LineSegmentIR("right"),
            LineSegmentIR("bottom"),
        ),
    )
    sketch = SketchIR(
        "TangentArcs",
        Plane.XY,
        (seed,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(refs[0], "radius", radius1),
                SketchLengthDimensionIR(refs[1], "radius", radius2),
            ),
            (
                SketchGeometricConstraintIR("horizontal", (refs[3],)),
                SketchGeometricConstraintIR("vertical", (refs[2],)),
                SketchGeometricConstraintIR(
                    "vertical", (c1, SketchReferenceIR("origin"))
                ),
                SketchGeometricConstraintIR("horizontal", (c1, c2)),
                SketchGeometricConstraintIR(
                    "vertical", (c2, SketchReferenceIR("vertex", 0, 2))
                ),
                SketchGeometricConstraintIR("tangent", (refs[0], refs[1])),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, r1, r2):
        first, second, right, bottom = _solved(backend, native_query, identity)
        assert first["type"] == second["type"] == "arc"
        joint = (r1, r1)
        top = (r1 + r2, r1 + r2)
        assert first["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert first["end_at"] == pytest.approx(joint, abs=1e-6)
        assert second["end_at"] == pytest.approx(joint, abs=1e-6)
        assert second["start_at"] == pytest.approx(top, abs=1e-6)
        assert first["end"] == second["end"]
        assert first["center_at"] == pytest.approx((0, r1), abs=1e-6)
        assert second["center_at"] == pytest.approx((r1 + r2, r1), abs=1e-6)
        assert first["radius"] == pytest.approx(r1)
        assert second["radius"] == pytest.approx(r2)
        assert right["start_at"] == pytest.approx(top, abs=1e-6)
        assert right["end_at"] == pytest.approx((r1 + r2, 0), abs=1e-6)
        assert bottom["start_at"] == pytest.approx((r1 + r2, 0), abs=1e-6)
        assert bottom["end_at"] == pytest.approx((0, 0), abs=1e-6)
        (body,) = backend.measure()
        assert body.closed
        expected = 5 * (r1**2 * (1 - math.pi / 4) + r1 * r2 + math.pi * r2**2 / 4)
        assert body.volume_mm3 == pytest.approx(expected)
        return tuple(curve["id"] for curve in (first, second, right, bottom))

    with native_session(output, command) as backend:
        model = ModelIR((Shape3DIR(ExtrudeIR(sketch, 5)),))
        (identity,) = backend.execute(model).created_sketches
        ids = check(backend, identity, 10, 6)
        for name, value in (("r1_mm", 12), ("r2_mm", 8)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 12, 8) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12, 8) == ids


@pytest.mark.verifies("VER-SKARC-EDIT", id="TEST-SKARC-POINT-ON-CIRCLE")
def test_point_on_circle_preserves_separate_centers(
    native_case, native_session, native_query
):
    """Given: A circular center constrained to another circle's perimeter.
    When: Edit both radii and reopen the sketch.
    Then: The center follows the perimeter rather than coinciding with its center.
    """
    output, command = native_case("related_point_on_circle")
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    first, second = SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)
    r1 = ParameterIR("r1_mm", LiteralIR(10), "mm")
    r2 = ParameterIR("r2_mm", LiteralIR(2), "mm")
    sketch = SketchIR(
        "PointOnCircle",
        Plane.XY,
        (Circle2DIR(20), Circle2DIR(4, (9, 1))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (first,),
            (
                SketchLengthDimensionIR(a, "radius", r1),
                SketchLengthDimensionIR(b, "radius", r2),
            ),
            (
                SketchGeometricConstraintIR("horizontal", (first, second)),
                SketchGeometricConstraintIR("point_on_curve", (second, a)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, size1, size2):
        first, second = _solved(backend, native_query, identity)
        assert first["center_at"] == pytest.approx((0, 0), abs=1e-6)
        assert second["center_at"] == pytest.approx((size1, 0), abs=1e-6)
        assert first["radius"] == pytest.approx(size1)
        assert second["radius"] == pytest.approx(size2)
        assert first["center"] != second["center"]
        return first["id"], second["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10, 2)
        for name, value in (("r1_mm", 12), ("r2_mm", 3)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 12, 3) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12, 3) == ids


@pytest.mark.verifies("VER-SKARC-EDIT", id="TEST-SKARC-POINT-ON-LINE")
def test_point_on_moving_line(native_case, native_session, native_query):
    """Given: A circle center held on a moving horizontal contour edge.
    When: Change the contour height and independent circle radius.
    Then: The center follows the exact edge and the reopened sketch retains both sizes.
    """
    output, command = native_case("related_point_on_line")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
    center = SketchReferenceIR("center", 1)
    origin = SketchReferenceIR("origin")
    height = ParameterIR("height_mm", LiteralIR(12), "mm")
    radius = ParameterIR("radius_mm", LiteralIR(2), "mm")
    contour = PathIR(
        tuple(
            PathVertexIR(point, name)
            for point, name in zip(
                ((-10, 0), (10, 0), (10.2, 11), (-9.8, 11.2)),
                ("a", "b", "c", "d"),
                strict=True,
            )
        ),
        tuple(LineSegmentIR(name) for name in ("bottom", "right", "top", "left")),
    )
    sketch = SketchIR(
        "PointOnLine",
        Plane.XY,
        (contour, Circle2DIR(4, (0.3, 10.5))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (
                SketchReferenceIR("vertex", 0, 0),
                SketchReferenceIR("vertex", 0, 1),
            ),
            (
                SketchLengthDimensionIR(refs[1], "length", height),
                SketchLengthDimensionIR(
                    SketchReferenceIR("curve", 1), "radius", radius
                ),
            ),
            (
                SketchGeometricConstraintIR("vertical", (refs[1],)),
                SketchGeometricConstraintIR("horizontal", (refs[2],)),
                SketchGeometricConstraintIR("vertical", (refs[3],)),
                SketchGeometricConstraintIR("vertical", (center, origin)),
                SketchGeometricConstraintIR("point_on_curve", (center, refs[2])),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, h, r):
        bottom, right, top, left, circle = _solved(backend, native_query, identity)
        points = ((-10, 0), (10, 0), (10, h), (-10, h), (-10, 0))
        for curve, start, end in zip(
            (bottom, right, top, left), points[:-1], points[1:], strict=True
        ):
            assert curve["start_at"] == pytest.approx(start, abs=1e-6)
            assert curve["end_at"] == pytest.approx(end, abs=1e-6)
        assert circle["center_at"] == pytest.approx((0, h), abs=1e-6)
        assert circle["radius"] == pytest.approx(r)
        return tuple(curve["id"] for curve in (bottom, right, top, left, circle))

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 12, 2)
        for name, value in (("height_mm", 16), ("radius_mm", 3)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 16, 3) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 16, 3) == ids


@pytest.mark.verifies("VER-SKARC-EDIT", id="TEST-SKARC-POINT-ON-ARC")
def test_point_on_moving_arc(native_case, native_session, native_query):
    """Given: A circle center held on the interior of a symmetric circular arc.
    When: Change both independent radii and reopen the saved sketch.
    Then: The point follows the arc rather than its chord, center or endpoint.
    """
    output, command = native_case("related_point_on_arc")
    arc = SketchReferenceIR("curve", 0, 0)
    center = SketchReferenceIR("center", 1)
    radius = ParameterIR("arc_mm", LiteralIR(10), "mm")
    other = ParameterIR("circle_mm", LiteralIR(2), "mm")
    seed = PathIR(
        (PathVertexIR((8, -6), "a"), PathVertexIR((8, 6), "b")),
        (ArcThroughSegmentIR("arc", (10, 0)), LineSegmentIR("chord")),
    )
    sketch = SketchIR(
        "PointOnArc",
        Plane.XY,
        (seed, Circle2DIR(4, (9.5, 0.5))),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (SketchReferenceIR("center", 0, 0),),
            (
                SketchLengthDimensionIR(arc, "radius", radius),
                SketchAngleDimensionIR(arc, "sweep", 90),
                SketchLengthDimensionIR(SketchReferenceIR("curve", 1), "radius", other),
            ),
            (
                SketchGeometricConstraintIR(
                    "vertical",
                    (
                        SketchReferenceIR("vertex", 0, 0),
                        SketchReferenceIR("vertex", 0, 1),
                    ),
                ),
                SketchGeometricConstraintIR(
                    "horizontal", (center, SketchReferenceIR("origin"))
                ),
                SketchGeometricConstraintIR("point_on_curve", (center, arc)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, r, small):
        arc, chord, circle = _solved(backend, native_query, identity)
        half = r / math.sqrt(2)
        assert arc["center_at"] == pytest.approx((0, 0), abs=1e-6)
        assert arc["start_at"] == pytest.approx((half, -half), abs=1e-6)
        assert arc["end_at"] == pytest.approx((half, half), abs=1e-6)
        assert arc["radius"] == pytest.approx(r)
        assert chord["start_at"] == pytest.approx((half, half), abs=1e-6)
        assert chord["end_at"] == pytest.approx((half, -half), abs=1e-6)
        assert circle["center_at"] == pytest.approx((r, 0), abs=1e-6)
        assert circle["radius"] == pytest.approx(small)
        return arc["id"], chord["id"], circle["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        ids = check(backend, identity, 10, 2)
        for name, value in (("arc_mm", 14), ("circle_mm", 3)):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
        assert check(backend, identity, 14, 3) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 14, 3) == ids


@pytest.mark.verifies("VER-SKPATH-EDIT", id="TEST-SKPATH-OPEN-EDIT")
@pytest.mark.parametrize("orientation", [1, -1])
def test_open_tangent_arc_edits(orientation, native_case, native_session, native_query):
    """Given: An open line and arc with a fixed start and exact tangent joint.
    When: Edit independent length, radius and signed sweep and reopen.
    Then: Preserve the analytic endpoints, center, curve identity and open topology.
    """
    output, command = native_case(f"related_open_arc_{orientation}")
    line, arc = (SketchReferenceIR("curve", 0, i) for i in range(2))
    sketch = SketchIR(
        "OpenArc",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((10, 0)),
                    PathVertexIR((15, orientation * 5)),
                ),
                (
                    LineSegmentIR("lead"),
                    ArcThroughSegmentIR("arc", (13.5, orientation * 1.5)),
                ),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(
                    line, "length", ParameterIR("length_mm", LiteralIR(10), "mm")
                ),
                SketchLengthDimensionIR(
                    arc, "radius", ParameterIR("radius_mm", LiteralIR(5), "mm")
                ),
                SketchAngleDimensionIR(
                    arc,
                    "sweep",
                    ParameterIR("sweep_deg", LiteralIR(orientation * 90), "deg"),
                ),
            ),
            (
                SketchGeometricConstraintIR("horizontal", (line,)),
                SketchGeometricConstraintIR("tangent", (line, arc)),
            ),
        ),
    )
    path = output / "model.sc"

    def check(backend, identity, length, radius, sweep):
        curves = _solved(backend, native_query, identity)
        assert len(curves) == 2
        (line,) = [curve for curve in curves if curve["type"] == "line"]
        (arc,) = [curve for curve in curves if curve["type"] == "arc"]
        joint = (length, 0)
        theta = math.radians(sweep)
        end = (
            length + radius * math.sin(theta),
            orientation * radius * (1 - math.cos(theta)),
        )
        assert line["start_at"] == pytest.approx((0, 0), abs=1e-6)
        assert line["end_at"] == pytest.approx(joint, abs=1e-6)
        assert arc["center_at"] == pytest.approx(
            (length, orientation * radius), abs=1e-6
        )
        assert arc["radius"] == pytest.approx(radius)
        start, finish = (joint, end) if orientation > 0 else (end, joint)
        assert arc["start_at"] == pytest.approx(start, abs=1e-6)
        assert arc["end_at"] == pytest.approx(finish, abs=1e-6)
        assert line["end"] == arc["start" if orientation > 0 else "end"]
        assert backend.measure() == ()
        return line["id"], arc["id"]

    with native_session(output, command) as backend:
        (identity,) = backend.execute(ModelIR((sketch,))).created_sketches
        identities = check(backend, identity, 10, 5, 90)
        for name, value in (
            ("length_mm", "12 mm"),
            ("radius_mm", "7 mm"),
            ("sweep_deg", f"{orientation * 120} deg"),
        ):
            assert (
                native_query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )["errors"]
                == []
            )
        assert check(backend, identity, 12, 7, 120) == identities
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, 12, 7, 120) == identities


@pytest.mark.verifies("VER-SKPATH-SHEET", id="TEST-SKPATH-MAJOR-ROLL")
def test_related_major_roll_contour(native_case, native_session, native_query):
    """Given: A related open path with two tangent arcs and two straight legs.
    When: Form a sheet, edit the major sweep and radius, save and reopen.
    Then: The exact arc joints, roll table and developed volume agree.
    """
    output, command = native_case("related_major_roll")
    lead, bend, leg, curl = (SketchReferenceIR("curve", 0, i) for i in range(4))
    sweep = ParameterIR("curl_deg", LiteralIR(-262), "deg")
    radius = ParameterIR("curl_mm", LiteralIR(1.7), "mm")
    chain = PathIR(
        (
            PathVertexIR((43, -2)),
            PathVertexIR((56.85, -2)),
            PathVertexIR((58.35, -3.5)),
            PathVertexIR((58.35, -16.3)),
            PathVertexIR((56.4134, -14.6165)),
        ),
        (
            LineSegmentIR("lead"),
            ArcThroughSegmentIR("bend", (57.91, -2.44)),
            LineSegmentIR("leg"),
            ArcThroughSegmentIR("curl", (55.54, -17.58)),
        ),
        closed=False,
    )
    sketch = SketchIR(
        "RelatedContour",
        Plane.XZ,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(lead, "length", 13.85),
                SketchLengthDimensionIR(bend, "radius", 1.5),
                SketchAngleDimensionIR(bend, "sweep", -90),
                SketchLengthDimensionIR(leg, "length", 12.8),
                SketchLengthDimensionIR(curl, "radius", radius),
                SketchAngleDimensionIR(curl, "sweep", sweep),
            ),
            (
                SketchGeometricConstraintIR("horizontal", (lead,)),
                SketchGeometricConstraintIR("tangent", (lead, bend)),
                SketchGeometricConstraintIR("tangent", (bend, leg)),
                SketchGeometricConstraintIR("tangent", (leg, curl)),
            ),
        ),
    )
    sheet = Shape3DIR(
        SheetContourFlangeIR(sketch, SheetRuleIR("Roll Rule", 0.7, 0.8, 0.42), 8.4),
        name="Roll",
    )
    path = output / "model.sc"

    def check(backend, identity, name, r, degrees):
        first, arc, second, last = _solved(backend, native_query, identity)
        assert [c["type"] for c in (first, arc, second, last)] == [
            "line",
            "arc",
            "line",
            "arc",
        ]
        assert first["start_at"] == pytest.approx((43, -2), abs=1e-6)
        assert first["end_at"] == pytest.approx((56.85, -2), abs=1e-6)
        assert arc["center_at"] == pytest.approx((56.85, -3.5), abs=1e-6)
        assert arc["radius"] == pytest.approx(1.5)
        assert second["start_at"] == pytest.approx((58.35, -3.5), abs=1e-6)
        assert second["end_at"] == pytest.approx((58.35, -16.3), abs=1e-6)
        assert last["center_at"] == pytest.approx((58.35 - r, -16.3), abs=1e-6)
        theta = math.radians(degrees)
        end = (58.35 - r + r * math.cos(theta), -16.3 - r * math.sin(theta))
        assert last["start_at"] == pytest.approx(end, abs=1e-6)
        assert last["radius"] == pytest.approx(r)
        assert first["end"] == arc["end"]
        assert arc["start"] == second["start"]
        assert second["end"] == last["end"]
        length = 13.85 + 12.8 + 1.15 * math.pi / 2 + (r - 0.35) * theta
        (body,) = backend.measure()
        assert body.name == name and body.closed
        assert body.volume_mm3 == pytest.approx(length * 8.4 * 0.7, abs=0.01)
        flat = native_query(
            backend, "sheet.flat_pattern", {"body": name, "summary": True}
        )
        assert flat["flat_size_mm"] == pytest.approx((length, 8.4, 0.7))
        assert flat["rolls"] == 2
        for roll, (angle, inside) in zip(
            flat["roll_table"], ((90, 0.8), (degrees, r - 0.7)), strict=True
        ):
            assert roll["angle_deg"] == pytest.approx(angle)
            assert roll["radius"] == pytest.approx(inside)
        return tuple(c["id"] for c in (first, arc, second, last))

    with native_session(output, command) as backend:
        executed = backend.execute(ModelIR((sheet,)))
        (identity,) = executed.created_sketches
        (name,) = executed.created_bodies
        ids = check(backend, identity, name, 1.7, 262)
        commands = [c.to_dict() for c in backend.last_commands]
        (flange,) = [c["params"] for c in commands if c["command"] == "sheet.flange"]
        assert flange["curves"] == list(ids)
        assert not any(c["command"] == "solid.extrude" for c in commands)
        for parameter, expression, r, degrees in (
            ("curl_deg", "-240 deg", 1.7, 240),
            ("curl_mm", "1.9 mm", 1.9, 240),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": parameter, "expression": expression},
            )
            assert result["errors"] == []
            assert check(backend, identity, name, r, degrees) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identity, name, 1.9, 240) == ids


@pytest.mark.verifies("VER-SKPROJ-EDIT", id="TEST-SKPROJ-EDIT")
@pytest.mark.parametrize("kind", ["circle", "line"])
def test_associative_projection_edits(kind, native_case, native_session, native_query):
    """Given: Separate extrusions with a target center on a projected original curve.
    When: Change source size and independent target radius, save and reopen.
    Then: Both solids and the exact live construction relationship follow the edits.
    """
    output, command = native_case(f"associated_projection_{kind}")
    size = ParameterIR("source_mm", LiteralIR(10), "mm")
    radius = ParameterIR("target_mm", LiteralIR(2), "mm")
    if kind == "circle":
        original = SketchIR(
            "Source",
            Plane.XY,
            (Circle2DIR(10),),
            dimensions=SketchDimensionsIR(
                (0,),
                (SketchReferenceIR("center", 0),),
                (
                    SketchLengthDimensionIR(
                        SketchReferenceIR("curve", 0), "radius", size
                    ),
                ),
            ),
        )
        reference = SketchReferenceIR("curve", 0)
    else:
        contour = PathIR(
            tuple(
                PathVertexIR(point, name)
                for point, name in zip(
                    ((0, -10), (10, -10), (10, 10), (0, 10)),
                    ("a", "b", "c", "d"),
                    strict=True,
                )
            ),
            tuple(LineSegmentIR(name) for name in ("bottom", "right", "top", "left")),
        )
        refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
        original = SketchIR(
            "Source",
            Plane.XY,
            (contour,),
            dimensions=SketchDimensionsIR(
                (0,),
                (SketchReferenceIR("vertex", 0, 0),),
                (
                    SketchLengthDimensionIR(refs[0], "length", size),
                    SketchLengthDimensionIR(refs[1], "length", 20),
                ),
                tuple(
                    SketchGeometricConstraintIR(axis, (ref,))
                    for axis, ref in zip(
                        ("horizontal", "vertical", "horizontal", "vertical"),
                        refs,
                        strict=True,
                    )
                ),
            ),
        )
        reference = refs[1]
    source = Shape3DIR(ExtrudeIR(original, 2), name="SourceBody")
    center = SketchReferenceIR("center", 0)
    target = SketchIR(
        "Target",
        Plane.XY,
        (Circle2DIR(4, (9.5, 0.3)),),
        projections=(SketchProjectionIR(source, reference),),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", radius),),
            (
                SketchGeometricConstraintIR(
                    "horizontal", (center, SketchReferenceIR("origin"))
                ),
                SketchGeometricConstraintIR(
                    "point_on_curve", (center, ProjectedCurveReferenceIR(0))
                ),
            ),
        ),
    )
    model = ModelIR((source, Shape3DIR(ExtrudeIR(target, -3), name="TargetBody")))
    path = output / "model.sc"

    def check(backend, identities, value, target_radius):
        source_id, target_id = identities
        source_curves = _solved(backend, native_query, source_id)
        inspected = native_query(backend, "sketch.inspect", {"sketch": target_id})
        (own,) = _solved(backend, native_query, target_id)
        (projected,) = [curve for curve in inspected["curves"] if curve["construction"]]
        (link,) = inspected["links"]
        assert link["source"] == {
            "type": "sketch_curve",
            "sketch": source_id,
            "curve": source_curves[0 if kind == "circle" else 1]["id"],
        }
        assert not link.get("lost", False) and not link.get("frozen", False)
        assert projected["link"] == link["id"]
        assert projected["type"] == kind and projected["fixed"]
        if kind == "circle":
            assert projected["radius"] == pytest.approx(value)
            assert projected["center_at"] == pytest.approx((0, 0), abs=1e-6)
            source_volume = 2 * math.pi * value**2
        else:
            assert projected["start_at"][0] == pytest.approx(value)
            assert projected["end_at"][0] == pytest.approx(value)
            source_volume = 40 * value
        assert own["center_at"] == pytest.approx((value, 0), abs=1e-6)
        assert own["radius"] == pytest.approx(target_radius)
        (profile,) = inspected["profiles"]
        assert profile["curves"] == [own["id"]]
        assert not profile.get("holes")
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"SourceBody", "TargetBody"}
        assert all(body.closed for body in bodies.values())
        assert bodies["SourceBody"].volume_mm3 == pytest.approx(source_volume)
        assert bodies["TargetBody"].volume_mm3 == pytest.approx(
            3 * math.pi * target_radius**2
        )
        return link["id"], projected["id"], own["id"]

    with native_session(output, command) as backend:
        executed = backend.execute(model)
        identities = executed.created_sketches
        assert len(identities) == 2
        ids = check(backend, identities, 10, 2)
        for name, value, expected in (
            ("source_mm", 14, (14, 2)),
            ("target_mm", 3, (14, 3)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identities, 14, 3) == ids
        for name, value, expected in (
            ("source_mm", 10, (10, 3)),
            ("target_mm", 2, (10, 2)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids


@pytest.mark.verifies("VER-SKPROJ-EDIT", id="TEST-SKPROJ-CONSTRUCTION")
def test_construction_projection_without_relation(
    native_case, native_session, native_query
):
    """Given: A linked construction circle with independent target material.
    When: Change source diameter and reopen without a consuming relation.
    Then: The projected geometry follows the source but adds no material.
    """
    output, command = native_case("projection_only")
    diameter = ParameterIR("diameter_mm", LiteralIR(10), "mm")
    original = SketchIR("Source", Plane.XY, (Circle2DIR(diameter),))
    source = Shape3DIR(ExtrudeIR(original, 2), name="SourceBody")
    target = SketchIR(
        "Target",
        Plane.XY,
        (Circle2DIR(4, (20, 0)),),
        projections=(SketchProjectionIR(source, SketchReferenceIR("curve", 0)),),
    )
    model = ModelIR((source, Shape3DIR(ExtrudeIR(target, -3), name="TargetBody")))
    path = output / "model.sc"

    def check(backend, identities, radius):
        source_id, target_id = identities
        source_sketch = native_query(backend, "sketch.inspect", {"sketch": source_id})
        (original_curve,) = source_sketch["curves"]
        inspected = native_query(backend, "sketch.inspect", {"sketch": target_id})
        (own,) = [curve for curve in inspected["curves"] if not curve["construction"]]
        (projected,) = [curve for curve in inspected["curves"] if curve["construction"]]
        (link,) = inspected["links"]
        assert link["source"] == {
            "type": "sketch_curve",
            "sketch": source_id,
            "curve": original_curve["id"],
        }
        assert not link.get("lost", False) and not link.get("frozen", False)
        assert projected["link"] == link["id"]
        assert projected["radius"] == pytest.approx(radius)
        assert original_curve["radius"] == pytest.approx(radius)
        assert own["radius"] == pytest.approx(2)
        assert own["center_at"] == pytest.approx((20, 0))
        (profile,) = inspected["profiles"]
        assert profile["curves"] == [own["id"]]
        assert not profile.get("holes")
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"SourceBody", "TargetBody"}
        assert all(body.closed for body in bodies.values())
        assert bodies["SourceBody"].volume_mm3 == pytest.approx(2 * math.pi * radius**2)
        assert bodies["TargetBody"].volume_mm3 == pytest.approx(12 * math.pi)
        return link["id"], projected["id"], own["id"]

    with native_session(output, command) as backend:
        identities = backend.execute(model).created_sketches
        ids = check(backend, identities, 5)
        result = native_query(
            backend,
            "parameters.change",
            {"name": "diameter_mm", "expression": "14 mm"},
        )
        assert result["errors"] == []
        assert check(backend, identities, 7) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identities, 7) == ids


@pytest.mark.verifies("VER-SKPROJ-EDIT", id="TEST-SKPROJ-MULTIPLE-LINKS")
def test_two_projected_members_drive_one_center(
    native_case, native_session, native_query
):
    """Given: A related rectangle and two distinct linked original segments.
    When: Constrain a circle center to both, then edit each size and reopen.
    Then: The exact links, solved center and both independent volumes agree.
    """
    output, command = native_case("two_projected_members")
    width = ParameterIR("width_mm", LiteralIR(10), "mm")
    height = ParameterIR("height_mm", LiteralIR(15), "mm")
    radius = ParameterIR("target_mm", LiteralIR(2), "mm")
    refs = tuple(SketchReferenceIR("curve", 0, i) for i in range(4))
    contour = PathIR(
        tuple(
            PathVertexIR(point, name)
            for point, name in zip(
                ((0, 0), (10, 0.2), (10.3, 15), (-0.2, 14.8)),
                ("a", "b", "c", "d"),
                strict=True,
            )
        ),
        tuple(LineSegmentIR(name) for name in ("bottom", "right", "top", "left")),
    )
    original = SketchIR(
        "SourceRectangle",
        Plane.XY,
        (contour,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(refs[0], "length", width),
                SketchLengthDimensionIR(refs[1], "length", height),
            ),
            tuple(
                SketchGeometricConstraintIR(
                    "horizontal" if i % 2 == 0 else "vertical", (ref,)
                )
                for i, ref in enumerate(refs)
            ),
        ),
    )
    source = Shape3DIR(ExtrudeIR(original, 2), name="SourceBody")
    center = SketchReferenceIR("center", 0)
    target = SketchIR(
        "TargetCircle",
        Plane.XY,
        (Circle2DIR(4, (9.5, 14.6)),),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", radius),),
            tuple(
                SketchGeometricConstraintIR(
                    "point_on_curve", (center, ProjectedCurveReferenceIR(i))
                )
                for i in range(2)
            ),
        ),
        projections=tuple(SketchProjectionIR(source, refs[i]) for i in (1, 2)),
    )
    model = ModelIR((source, Shape3DIR(ExtrudeIR(target, -3), name="TargetBody")))
    assert {parameter.name for parameter in model.parameters} == {
        "width_mm",
        "height_mm",
        "target_mm",
    }
    assert len(model.parameters) == 3
    path = output / "model.sc"

    def check(backend, identities, w, h, r):
        source_id, target_id = identities
        source_curves = _solved(backend, native_query, source_id)
        corners = ((0, 0), (w, 0), (w, h), (0, h))
        assert len(source_curves) == 4
        for i, curve in enumerate(source_curves):
            assert curve["type"] == "line"
            assert curve["start_at"] == pytest.approx(corners[i], abs=1e-6)
            assert curve["end_at"] == pytest.approx(corners[(i + 1) % 4], abs=1e-6)
        source_info = native_query(backend, "sketch.inspect", {"sketch": source_id})
        (source_profile,) = source_info["profiles"]
        assert set(source_profile["curves"]) == {c["id"] for c in source_curves}
        assert not source_profile.get("holes")

        observed = native_query(backend, "sketch.inspect", {"sketch": target_id})
        assert observed["dof"] == 0
        assert observed["fully_constrained"] is True
        assert observed["failing"] == []
        (own,) = [c for c in observed["curves"] if not c["construction"]]
        assert own["type"] == "circle"
        assert own["center_at"] == pytest.approx((w, h), abs=1e-6)
        assert own["radius"] == pytest.approx(r)
        projected = [c for c in observed["curves"] if c["construction"]]
        assert len(projected) == len(observed["links"]) == 2
        links = {
            link["source"]["curve"]: link
            for link in observed["links"]
            if link["source"]["type"] == "sketch_curve"
        }
        assert set(links) == {source_curves[i]["id"] for i in (1, 2)}
        projected_by_link = {curve["link"]: curve for curve in projected}
        point_ids = {point["id"]: point for point in observed["points"]}
        identities_by_member = []
        for i in (1, 2):
            link = links[source_curves[i]["id"]]
            assert link["kind"] == "project"
            assert link["source"]["sketch"] == source_id
            assert not link.get("lost", False) and not link.get("frozen", False)
            curve = projected_by_link[link["id"]]
            assert curve["type"] == "line"
            assert curve["fixed"] and curve["fully_constrained"]
            actual = sorted((tuple(curve["start_at"]), tuple(curve["end_at"])))
            expected = sorted((corners[i], corners[(i + 1) % 4]))
            for actual_point, expected_point in zip(actual, expected, strict=True):
                assert actual_point == pytest.approx(expected_point, abs=1e-6)
            for member in ("start", "end"):
                point = point_ids[curve[member]]
                assert point["link"] == link["id"] and point["fixed"]
            identities_by_member.append(
                (link["id"], curve["id"], curve["start"], curve["end"])
            )
        assert len({identity[0] for identity in identities_by_member}) == 2
        assert len({identity[1] for identity in identities_by_member}) == 2

        relations = [
            constraint
            for constraint in observed["constraints"]
            if constraint["type"] == "point_on_curve"
        ]
        assert len(relations) == 2
        assert {
            (
                observed["points"][constraint["p"]]["id"],
                observed["curves"][constraint["c"]]["id"],
            )
            for constraint in relations
        } == {(own["center"], curve["id"]) for curve in projected}
        (profile,) = observed["profiles"]
        assert profile["curves"] == [own["id"]]
        assert not profile.get("holes")
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"SourceBody", "TargetBody"}
        assert all(body.closed for body in bodies.values())
        assert bodies["SourceBody"].volume_mm3 == pytest.approx(2 * w * h)
        assert bodies["TargetBody"].volume_mm3 == pytest.approx(3 * math.pi * r**2)
        return (
            tuple(curve["id"] for curve in source_curves),
            tuple(identities_by_member),
            own["id"],
            own["center"],
            tuple(sorted(constraint["id"] for constraint in relations)),
        )

    with native_session(output, command) as backend:
        identities = backend.execute(model).created_sketches
        assert len(identities) == 2
        ids = check(backend, identities, 10, 15, 2)
        for name, value, expected in (
            ("width_mm", 12, (12, 15, 2)),
            ("height_mm", 17, (12, 17, 2)),
            ("target_mm", 3, (12, 17, 3)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identities, 12, 17, 3) == ids
        for name, value, expected in (
            ("width_mm", 10, (10, 17, 3)),
            ("height_mm", 15, (10, 15, 3)),
            ("target_mm", 2, (10, 15, 2)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids


@pytest.mark.verifies("VER-SKCOORD-EDIT", id="TEST-SKCOORD-INDEPENDENT-ROOTS")
def test_related_extrusion_and_revolve_keep_independent_roots(
    native_case, native_session, native_query
):
    """Given: Separate related disk and stepped crown roots in one model.
    When: Edit each body's own radius, save, reopen and restore.
    Then: Each exact sketch and independent solid geometry remain associated.
    """
    output, command = native_case("related_independent_roots")
    radius = ParameterIR("disk_mm", LiteralIR(5), "mm")
    center = (60, 0)
    disk = SketchIR(
        "RelatedDisk",
        Plane.XY,
        (Circle2DIR(10, center),),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("center", 0),),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", radius),),
        ),
    )
    (crown,) = _crown_model().objects
    assert isinstance(crown, Shape3DIR)
    model = ModelIR(
        (
            Shape3DIR(ExtrudeIR(disk, 4), name="DiskBody"),
            Shape3DIR(crown.geometry, name="CrownBody"),
        )
    )
    assert len(model.parameters) == 6
    assert {parameter.name for parameter in model.parameters} == {
        "disk_mm",
        "stem_mm",
        "head_mm",
        "height_mm",
        "wall_mm",
        "crown_mm",
    }
    path = output / "model.sc"

    def check(backend, identities, disk_radius, crown_radius):
        disk_id, crown_id = identities
        (circle,) = _solved(backend, native_query, disk_id)
        assert circle["type"] == "circle"
        assert circle["center_at"] == pytest.approx(center, abs=1e-6)
        assert circle["radius"] == pytest.approx(disk_radius)
        bodies = {body.name: body for body in backend.measure()}
        assert set(bodies) == {"DiskBody", "CrownBody"}
        assert all(body.closed for body in bodies.values())
        assert bodies["DiskBody"].volume_mm3 == pytest.approx(
            4 * math.pi * disk_radius**2
        )
        crown_curves = _crown(
            backend,
            native_query,
            crown_id,
            14,
            22,
            35,
            16,
            crown_radius,
            body=bodies["CrownBody"],
        )
        return circle["id"], circle["center"], crown_curves

    with native_session(output, command) as backend:
        identities = backend.execute(model).created_sketches
        assert len(identities) == 2
        ids = check(backend, identities, 5, 130)
        for name, value, expected in (
            ("disk_mm", 7, (7, 130)),
            ("crown_mm", 150, (7, 150)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert check(backend, identities, 7, 150) == ids
        for name, value, expected in (
            ("disk_mm", 5, (5, 150)),
            ("crown_mm", 130, (5, 130)),
        ):
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert check(backend, identities, *expected) == ids
