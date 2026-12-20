"""Verify the neutral driving dimension contract independently of a solver."""

from dataclasses import dataclass, replace

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.primitives2d.rectangle import Rectangle2DIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_dimensions import (
    SketchAngleDimensionIR,
    SketchCoordinateDimensionIR,
    SketchDimensionIR,
    SketchDimensionsIR,
    SketchGeometricConstraintIR,
    SketchLengthDimensionIR,
)
from cbpf.ir.sketch_reference import (
    ProjectedCurveReferenceIR,
    SketchProjectionIR,
    SketchReferenceIR,
    resolve_sketch_curve,
    resolve_sketch_reference,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


def _contour():
    return PathIR(
        (PathVertexIR((10, 0), "a"), PathVertexIR((0, 10), "b")),
        (ArcThroughSegmentIR("arc", (7, 7)), LineSegmentIR("chord")),
    )


@pytest.mark.verifies("VER-SKDIM-INTENT", id="TEST-SKDIM-INTENT")
def test_typed_dimensions_keep_expression_and_units():
    """Given: A related arc and chord with distinct driving length and angle parameters.
    When: Serialize the sketch and resolve declarations.
    Then: Preserve the original expression identity, signed value and field unit roles.
    """
    radius = ParameterIR("radius", LiteralIR(10))
    turn = ParameterIR("turn", LiteralIR(-90))
    arc = SketchReferenceIR("curve", 0, 0)
    chord = SketchReferenceIR("curve", 0, 1)
    relations = SketchDimensionsIR(
        (0,),
        (SketchReferenceIR("vertex", 0, 0),),
        (
            SketchLengthDimensionIR(arc, "radius", radius),
            SketchAngleDimensionIR(arc, "sweep", turn),
            SketchAngleDimensionIR(chord, "angle", 45),
        ),
    )
    old = SketchIR("Section", Plane.XY, (_contour(),))
    sketch = replace(old, dimensions=relations)
    assert sketch.to_dict() == {
        **old.to_dict(),
        "dimensions": {
            "seed_sources": [0],
            "anchors": [{"kind": "vertex", "entity": 0, "member": 0}],
            "dimensions": [
                {"kind": "radius", "target": arc.to_dict(), "value": radius.to_dict()},
                {"kind": "sweep", "target": arc.to_dict(), "value": turn.to_dict()},
                {"kind": "angle", "target": chord.to_dict(), "value": 45},
            ],
        },
    }
    assert [(p.name, p.unit) for p in resolve_parameters(sketch)] == [
        ("radius", "mm"),
        ("turn", "deg"),
    ]
    assert "dimensions" not in old.to_dict()


@pytest.mark.parametrize(
    "kind,value",
    [
        ("length", 0),
        ("radius", -1),
        ("diameter", True),
        ("radius", float("inf")),
        ("length", float("nan")),
    ],
)
@pytest.mark.verifies("VER-SKDIM-INVALID", id="TEST-SKDIM-SIZE")
def test_invalid_size(kind, value):
    """Given: A nonpositive, nonfinite or Boolean size.
    When: Construct a driving dimension.
    Then: Refuse the invalid value before execution.
    """
    with pytest.raises(ForgeError, match="driving"):
        SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 0), kind, value)


@pytest.mark.parametrize("value", [0, -360, 360, 361, float("inf"), True])
@pytest.mark.verifies("VER-SKDIM-INVALID", id="TEST-SKDIM-SWEEP")
def test_invalid_sweep(value):
    """Given: A zero, full-turn or invalid sweep.
    When: Construct a driving arc sweep.
    Then: Refuse a nonclosed arc's invalid scalar.
    """
    with pytest.raises(ForgeError):
        SketchAngleDimensionIR(SketchReferenceIR("curve", 0, 0), "sweep", value)


@pytest.mark.parametrize("value", [-270, -90, 90, 270])
@pytest.mark.verifies("VER-SKDIM-INTENT", id="TEST-SKDIM-SIGNED")
def test_signed_sweep(value):
    """Given: A valid signed arc sweep.
    When: Serialize the dimension.
    Then: Preserve its sign and major/minor intent without normalization.
    """
    dim = SketchAngleDimensionIR(SketchReferenceIR("curve", 0, 0), "sweep", value)
    assert dim.to_dict()["value"] == value


@pytest.mark.parametrize(
    "dimension",
    [
        SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 0), "length", 10),
        SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 1), "radius", 10),
        SketchAngleDimensionIR(SketchReferenceIR("curve", 0, 1), "sweep", 90),
        SketchAngleDimensionIR(SketchReferenceIR("curve", 0, 0), "angle", 90),
    ],
)
@pytest.mark.verifies("VER-SKDIM-INVALID", id="TEST-SKDIM-OPERANDS")
def test_curve_kind_mismatch(dimension):
    """Given: An arc/chord contour and an incompatible dimension.
    When: Validate the complete sketch.
    Then: Reject the operand rather than infer an alternative dimension.
    """
    with pytest.raises(ForgeError, match="incompatible"):
        SketchIR(
            "Section",
            Plane.XY,
            (_contour(),),
            dimensions=SketchDimensionsIR(
                (0,), (SketchReferenceIR("vertex", 0, 0),), (dimension,)
            ),
        )


@pytest.mark.verifies("VER-SKDIM-INVALID", id="TEST-SKDIM-DUPLICATE")
def test_radius_diameter_conflict():
    """Given: Radius and diameter constraints on the same circular curve.
    When: Validate even initially consistent values.
    Then: Refuse duplicate driving size intent.
    """
    ref = SketchReferenceIR("curve", 0)
    with pytest.raises(ForgeError, match="Duplicate"):
        SketchIR(
            "Circle",
            Plane.XY,
            (Circle2DIR(10),),
            dimensions=SketchDimensionsIR(
                (0,),
                (SketchReferenceIR("center", 0),),
                (
                    SketchLengthDimensionIR(ref, "radius", 5),
                    SketchLengthDimensionIR(ref, "diameter", 10),
                ),
            ),
        )


@pytest.mark.verifies("VER-SKDIM-SEEDS", id="TEST-SKDIM-SEEDS")
def test_symbolic_seed_is_not_discarded():
    """Given: A legacy circle diameter driven by a named parameter.
    When: Try to treat that diameter as a numeric solver seed.
    Then: Refuse the conversion; the legacy declaration remains intact.
    """
    diameter = ParameterIR("diameter", LiteralIR(10))
    circle = Circle2DIR(diameter)
    sketch = SketchIR("Legacy", Plane.XY, (circle,))
    relation = SketchDimensionsIR(
        (0,),
        (SketchReferenceIR("center", 0),),
        (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", 5),),
    )
    with pytest.raises(ForgeError, match="Symbolic geometry"):
        replace(sketch, dimensions=relation)
    assert resolve_parameters(sketch)[0].name == "diameter"
    assert sketch.to_dict()["entities"] == [circle.to_dict()]


@pytest.mark.verifies("VER-SKDIM-INTENT", id="TEST-SKDIM-UNIT-CONFLICT")
def test_shared_length_angle_parameter_refused():
    """Given: The same undeclared-unit scalar drives radius and sweep.
    When: Resolve the complete sketch's parameters.
    Then: Reject the conflicting length and angle roles.
    """
    value = ParameterIR("quantity", LiteralIR(10))
    arc = SketchReferenceIR("curve", 0, 0)
    sketch = SketchIR(
        "Section",
        Plane.XY,
        (_contour(),),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(arc, "radius", value),
                SketchAngleDimensionIR(arc, "sweep", value),
            ),
        ),
    )
    with pytest.raises(ForgeError, match="requires"):
        resolve_parameters(sketch)


@pytest.mark.verifies("VER-SKDIM-INTENT", id="TEST-SKDIM-OPEN")
def test_open_line_dimensions():
    """Given: An explicitly anchored standalone line chain.
    When: Author independent length and heading.
    Then: Preserve the open-chain relative reference and seed coordinates.
    """
    chain = PathIR(
        (
            PathVertexIR((2, 3)),
            PathVertexIR((12, 3)),
        ),
        (LineSegmentIR("line"),),
        closed=False,
    )
    target = SketchReferenceIR("curve", 0, 0)
    sketch = SketchIR(
        "Line",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchLengthDimensionIR(target, "length", 20),
                SketchAngleDimensionIR(target, "angle", 135),
            ),
        ),
    )
    assert sketch.to_dict()["entities"][0] == chain.to_dict()
    assert sketch.to_dict()["dimensions"]["seed_sources"] == [0]


@pytest.mark.parametrize("seeds", [(), (1,), (False,), (0, 0)])
@pytest.mark.verifies("VER-SKDIM-SEEDS", id="TEST-SKDIM-EXPLICIT-SEEDS")
def test_explicit_seed_selection(seeds):
    """Given: A circle with absent, foreign, Boolean or repeated seed addresses.
    When: Validate the related sketch.
    Then: Reject implicit or malformed source selection.
    """
    with pytest.raises(ForgeError, match="numeric seed"):
        SketchIR(
            "Circle",
            Plane.XY,
            (Circle2DIR(10),),
            dimensions=SketchDimensionsIR(
                seeds,
                (SketchReferenceIR("center", 0),),
                (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", 5),),
            ),
        )


@pytest.mark.verifies("VER-SKREL-INTENT", id="TEST-SKREL-INTENT")
def test_geometric_constraints_keep_owner_local_intent():
    """Given: A chain with geometric relations and no implicit point anchor.
    When: Serialize the typed relationships.
    Then: Preserve the exact operands and explicit origin reference.
    """
    first = SketchReferenceIR("curve", 0, 0)
    second = SketchReferenceIR("curve", 0, 1)
    start = SketchReferenceIR("vertex", 0, 0)
    origin = SketchReferenceIR("origin")
    chain = PathIR(
        (
            PathVertexIR((1, 1)),
            PathVertexIR((10, 2)),
            PathVertexIR((11, 12)),
        ),
        (LineSegmentIR("first"), LineSegmentIR("second")),
        closed=False,
    )
    constraints = (
        SketchGeometricConstraintIR("coincident", (start, origin)),
        SketchGeometricConstraintIR("horizontal", (first,)),
        SketchGeometricConstraintIR("perpendicular", (first, second)),
        SketchGeometricConstraintIR("equal", (first, second)),
    )
    sketch = SketchIR(
        "Chain",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,), (), (SketchLengthDimensionIR(first, "length", 10),), constraints
        ),
    )
    assert sketch.to_dict()["dimensions"] == {
        "seed_sources": [0],
        "anchors": [],
        "dimensions": [{"kind": "length", "target": first.to_dict(), "value": 10}],
        "constraints": [
            {"kind": "coincident", "operands": [start.to_dict(), origin.to_dict()]},
            {"kind": "horizontal", "operands": [first.to_dict()]},
            {"kind": "perpendicular", "operands": [first.to_dict(), second.to_dict()]},
            {"kind": "equal", "operands": [first.to_dict(), second.to_dict()]},
        ],
    }


@pytest.mark.parametrize(
    "kind,operands",
    [
        ("horizontal", (SketchReferenceIR("curve", 0),)),
        ("parallel", (SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1))),
        ("coincident", (SketchReferenceIR("curve", 0), SketchReferenceIR("origin"))),
        ("equal", (SketchReferenceIR("center", 0), SketchReferenceIR("center", 1))),
        ("vertical", (SketchReferenceIR("center", 0), SketchReferenceIR("axis_y"))),
    ],
)
@pytest.mark.verifies("VER-SKREL-INVALID", id="TEST-SKREL-OPERANDS")
def test_geometric_operand_mismatch(kind, operands):
    """Given: Two round sources and incompatible geometric operand roles.
    When: Validate the complete sketch.
    Then: Refuse the relation before backend execution.
    """
    with pytest.raises(ForgeError, match="Incompatible"):
        SketchIR(
            "Circles",
            Plane.XY,
            (Circle2DIR(10), Circle2DIR(10, (20, 0))),
            dimensions=SketchDimensionsIR(
                (0, 1), (), (), (SketchGeometricConstraintIR(kind, operands),)
            ),
        )


@pytest.mark.verifies("VER-SKREL-INVALID", id="TEST-SKREL-DUPLICATE")
def test_reversed_geometric_pair_refused():
    """Given: A repeated equal relation with the operand order reversed.
    When: Validate the related sketch.
    Then: Refuse duplicate intent without adding a solver constraint.
    """
    a, b = SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)
    with pytest.raises(ForgeError, match="Duplicate geometric"):
        SketchIR(
            "Circles",
            Plane.XY,
            (Circle2DIR(10), Circle2DIR(10, (20, 0))),
            dimensions=SketchDimensionsIR(
                (0, 1),
                (),
                (),
                (
                    SketchGeometricConstraintIR("equal", (a, b)),
                    SketchGeometricConstraintIR("equal", (b, a)),
                ),
            ),
        )


@pytest.mark.verifies("VER-SKCOORD-INTENT", id="TEST-SKCOORD-INTENT")
def test_independent_point_coordinates():
    """Given: A line with two explicit endpoint coordinates in length units.
    When: Serialize the sketch and resolve parameter declarations.
    Then: Preserve both axis roles, the target and the original expressions.
    """
    target = SketchReferenceIR("vertex", 0, 1)
    x = ParameterIR("end_x", LiteralIR(12))
    y = ParameterIR("end_y", LiteralIR(8))
    sketch = SketchIR(
        "Coordinates",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((11, 7)),
                ),
                (LineSegmentIR("line"),),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchCoordinateDimensionIR(target, "x", x),
                SketchCoordinateDimensionIR(target, "y", y),
            ),
        ),
    )
    assert sketch.to_dict()["dimensions"]["dimensions"] == [
        {
            "kind": "coordinate",
            "target": target.to_dict(),
            "axis": "x",
            "value": x.to_dict(),
        },
        {
            "kind": "coordinate",
            "target": target.to_dict(),
            "axis": "y",
            "value": y.to_dict(),
        },
    ]
    assert [(p.name, p.unit) for p in resolve_parameters(sketch)] == [
        ("end_x", "mm"),
        ("end_y", "mm"),
    ]


@pytest.mark.parametrize("value", [0, -1, True, float("inf"), float("nan")])
@pytest.mark.verifies("VER-SKCOORD-INVALID", id="TEST-SKCOORD-VALUE")
def test_unqualified_coordinate_values(value):
    """Given: A zero, negative, Boolean or nonfinite coordinate.
    When: Construct the initial positive-coordinate dimension.
    Then: Refuse the unsupported value rather than silently normalize it.
    """
    with pytest.raises(ForgeError):
        SketchCoordinateDimensionIR(SketchReferenceIR("vertex", 0, 1), "x", value)


@pytest.mark.parametrize("kind", ["curve", "origin", "axis_x", "axis_y"])
@pytest.mark.verifies("VER-SKCOORD-INVALID", id="TEST-SKCOORD-TARGET")
def test_coordinate_requires_vertex(kind):
    """Given: A curve or datum rather than an authored vertex.
    When: Declare a driving point coordinate.
    Then: Reject the unsupported operand.
    """
    with pytest.raises(ForgeError, match="authored vertex"):
        SketchCoordinateDimensionIR(SketchReferenceIR(kind), "x", 10)


@pytest.mark.verifies("VER-SKCOORD-INVALID", id="TEST-SKCOORD-DUPLICATE")
def test_duplicate_coordinate_axis():
    """Given: Two driving X coordinates on the same vertex.
    When: Validate the complete sketch.
    Then: Reject the duplicate axis even if both values agree.
    """
    target = SketchReferenceIR("vertex", 0, 1)
    with pytest.raises(ForgeError, match="Duplicate driving point coordinate"):
        SketchIR(
            "Coordinates",
            Plane.XY,
            (
                PathIR(
                    (
                        PathVertexIR((0, 0)),
                        PathVertexIR((11, 7)),
                    ),
                    (LineSegmentIR("line"),),
                    closed=False,
                ),
            ),
            dimensions=SketchDimensionsIR(
                (0,),
                (SketchReferenceIR("vertex", 0, 0),),
                (
                    SketchCoordinateDimensionIR(target, "x", 12),
                    SketchCoordinateDimensionIR(target, "x", 12),
                ),
            ),
        )


@pytest.mark.parametrize(
    "kind,operands",
    [
        ("tangent", (SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1))),
        (
            "point_on_curve",
            (SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)),
        ),
        (
            "point_on_curve",
            (SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)),
        ),
    ],
)
@pytest.mark.verifies("VER-SKARC-INVALID", id="TEST-SKARC-OPERANDS")
def test_arc_relationship_invalid_operands(kind, operands):
    """Given: Disconnected round curves or an invalid point/curve pair.
    When: Validate the bounded connected relationship contract.
    Then: Refuse it instead of inferring a different relationship.
    """
    with pytest.raises(ForgeError, match="Incompatible"):
        SketchIR(
            "Circles",
            Plane.XY,
            (Circle2DIR(10), Circle2DIR(10, (30, 0))),
            dimensions=SketchDimensionsIR(
                (0, 1), (), (), (SketchGeometricConstraintIR(kind, operands),)
            ),
        )


@pytest.mark.verifies("VER-SKCOORD-INTENT", id="TEST-SKCOORD-UNIT-CONFLICT")
def test_coordinate_parameter_cannot_also_drive_angle():
    """Given: A single untyped parameter used for position and line heading.
    When: Resolve the complete sketch's unit roles.
    Then: Reject incompatible length and angle usage before execution.
    """
    value = ParameterIR("quantity", LiteralIR(10))
    sketch = SketchIR(
        "CoordinateAngle",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((0, 0)),
                    PathVertexIR((12, 8)),
                ),
                (LineSegmentIR("line"),),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (
                SketchCoordinateDimensionIR(
                    SketchReferenceIR("vertex", 0, 1), "x", value
                ),
                SketchAngleDimensionIR(
                    SketchReferenceIR("curve", 0, 0), "angle", value
                ),
            ),
        ),
    )
    with pytest.raises(ForgeError, match="requires"):
        resolve_parameters(sketch)


@pytest.mark.parametrize("member", [3, 7])
@pytest.mark.verifies("VER-SKCOORD-INVALID", id="TEST-SKCOORD-FOREIGN-VERTEX")
def test_coordinate_requires_existing_vertex(member):
    """Given: An index outside the original line chain.
    When: Validate a driving coordinate on that index.
    Then: Refuse the unresolved vertex rather than select another point.
    """
    with pytest.raises(ForgeError, match="Unknown sketch vertex"):
        SketchIR(
            "Coordinate",
            Plane.XY,
            (
                PathIR(
                    (
                        PathVertexIR((0, 0)),
                        PathVertexIR((11, 7)),
                    ),
                    (LineSegmentIR("line"),),
                    closed=False,
                ),
            ),
            dimensions=SketchDimensionsIR(
                (0,),
                (SketchReferenceIR("vertex", 0, 0),),
                (
                    SketchCoordinateDimensionIR(
                        SketchReferenceIR("vertex", 0, member), "x", 12
                    ),
                ),
            ),
        )


@pytest.mark.parametrize("pair", [(0, 1), (0, 2)])
@pytest.mark.verifies("VER-SKARC-INVALID", id="TEST-SKARC-NONADJACENT")
def test_tangent_requires_adjacent_arc_and_curve(pair):
    """Given: A closed contour with two consecutive lines and a nonadjacent arc.
    When: Request line-line or disconnected line-arc tangency.
    Then: Reject an unsupported pair even within the same owner.
    """
    contour = PathIR(
        (
            PathVertexIR((0, 0), "a"),
            PathVertexIR((10, 0), "b"),
            PathVertexIR((10, 10), "c"),
            PathVertexIR((0, 10), "d"),
        ),
        (
            LineSegmentIR("bottom"),
            LineSegmentIR("right"),
            ArcThroughSegmentIR("arc", (5, 12)),
            LineSegmentIR("left"),
        ),
    )
    refs = tuple(SketchReferenceIR("curve", 0, index) for index in pair)
    with pytest.raises(ForgeError, match="Incompatible"):
        SketchIR(
            "Tangent",
            Plane.XY,
            (contour,),
            dimensions=SketchDimensionsIR(
                (0,), (), (), (SketchGeometricConstraintIR("tangent", refs),)
            ),
        )


@pytest.mark.verifies("VER-SKPATH-INTENT", id="TEST-SKPATH-RELATED-OPEN")
def test_related_open_arc_intent():
    """Given: A line followed by a three-point arc with independent dimensions.
    When: Construct the related sketch.
    Then: Preserve the shared arc wire form and exact open owner.
    """
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((10, 0)),
            PathVertexIR((15, 5)),
        ),
        (LineSegmentIR("lead"), ArcThroughSegmentIR("arc", (13, 1))),
        closed=False,
    )
    arc = SketchReferenceIR("curve", 0, 1)
    relation = SketchDimensionsIR(
        (0,),
        (SketchReferenceIR("vertex", 0, 0),),
        (SketchLengthDimensionIR(arc, "radius", 5),),
    )
    sketch = SketchIR("OpenArc", Plane.XY, (chain,), dimensions=relation)
    assert sketch.to_dict()["entities"][0] == {
        "type": "open_chain",
        "points": [[0, 0], [10, 0], [15, 5]],
        "segments": [
            {"type": "line", "name": "lead"},
            {"type": "arc_three_point", "name": "arc", "through": [13, 1]},
        ],
    }
    with pytest.raises(ForgeError, match="explicit related seeds"):
        SketchIR("Unqualified", Plane.XY, (chain,))


@pytest.mark.parametrize("through", [(10, 0), (15, 5), (12, 2)])
@pytest.mark.verifies("VER-SKPATH-INTENT", id="TEST-SKPATH-INVALID-ARC")
def test_open_and_closed_three_point_validity(through):
    """Given: An invalid through point.
    When: Construct either path topology.
    Then: The common validity rules refuse the same arc.
    """
    arc = ArcThroughSegmentIR("arc", through)
    with pytest.raises(ForgeError, match="Arc"):
        PathIR(
            (
                PathVertexIR((10, 0)),
                PathVertexIR((15, 5)),
            ),
            (arc,),
            closed=False,
        )
    with pytest.raises(ForgeError, match="Arc"):
        PathIR(
            (PathVertexIR((10, 0), "a"), PathVertexIR((15, 5), "b")),
            (arc, LineSegmentIR("chord")),
        )


@pytest.mark.verifies("VER-SKPATH-INTENT", id="TEST-SKPATH-SEED-REJECT")
def test_open_arc_seed_boundaries():
    """Given: A symbolic through point or legacy fixed-endpoint tangent arc.
    When: Declare the chain as related seed geometry.
    Then: Neither is silently converted to a numeric three-point seed.
    """
    points = ((0, 0), (10, 0), (15, 5))
    relation = SketchDimensionsIR(
        (0,),
        (SketchReferenceIR("vertex", 0, 0),),
        (SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 0), "length", 10),),
    )
    for segment, message in (
        (ArcThroughSegmentIR("arc", (ParameterIR("x", LiteralIR(13)), 1)), "Symbolic"),
        (TangentArcSegmentIR("arc"), "three-point arc seeds"),
    ):
        chain = PathIR(
            tuple(PathVertexIR(point) for point in points),
            (LineSegmentIR("lead"), segment),
            closed=False,
        )
        with pytest.raises(ForgeError, match=message):
            SketchIR("Rejected", Plane.XY, (chain,), dimensions=relation)
    legacy = PathIR(
        tuple(PathVertexIR(point) for point in points),
        (LineSegmentIR("lead"), TangentArcSegmentIR("arc")),
        closed=False,
    )
    assert SketchIR("Legacy", Plane.XY, (legacy,)).to_dict()["entities"][0]["segments"][
        1
    ] == {"type": "arc_tangent", "name": "arc"}


@pytest.mark.verifies("VER-SKPROJ-INTENT", id="TEST-SKPROJ-INTENT")
def test_linked_projection_intent_and_parameter_discovery():
    """Given: A direct source extrusion and a target with its own circle.
    When: Author a projected curve relationship and serialize the model.
    Then: Preserve the source and separate target-local projection address.
    """
    diameter = ParameterIR("diameter_mm", LiteralIR(10), "mm")
    original = SketchIR("Source", Plane.XY, (Circle2DIR(diameter),))
    source = Shape3DIR(ExtrudeIR(original, 2))
    projection = SketchProjectionIR(source, SketchReferenceIR("curve", 0))
    point = SketchReferenceIR("center", 0)
    curve = ProjectedCurveReferenceIR(0)
    target = SketchIR(
        "Target",
        Plane.XY,
        (Circle2DIR(4, (5, 0)),),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "radius", 2),),
            (
                SketchGeometricConstraintIR(
                    "horizontal", (point, SketchReferenceIR("origin"))
                ),
                SketchGeometricConstraintIR("point_on_curve", (point, curve)),
            ),
        ),
        projections=(projection,),
    )
    model = ModelIR((source, Shape3DIR(ExtrudeIR(target, -3))))
    assert projection.source is source and projection.sketch is original
    assert target.to_dict()["projections"] == [
        {
            "source": source.to_dict(),
            "reference": {"kind": "curve", "entity": 0},
            "construction": True,
        }
    ]
    assert target.to_dict()["dimensions"]["constraints"][-1]["operands"] == [
        point.to_dict(),
        {"kind": "projected_curve", "index": 0},
    ]
    assert [(p.name, p.unit) for p in model.parameters] == [("diameter_mm", "mm")]
    assert "projections" not in original.to_dict()


@pytest.mark.verifies("VER-SKPROJ-INTENT", id="TEST-SKPROJ-INVALID")
def test_projection_scope_and_reference_roles():
    """Given: An original circle and a linked construction curve.
    When: Use invalid source, plane, slot or operand combinations.
    Then: Reject them without implicit source selection.
    """
    original = SketchIR("Source", Plane.XY, (Circle2DIR(10),))
    source = Shape3DIR(ExtrudeIR(original, 2))
    projection = SketchProjectionIR(source, SketchReferenceIR("curve", 0))
    target = SketchIR("Target", Plane.XY, (Circle2DIR(4),), projections=(projection,))
    with pytest.raises(ForgeError):
        SketchProjectionIR(source, SketchReferenceIR("center", 0))
    with pytest.raises(ForgeError):
        SketchProjectionIR(source, SketchReferenceIR("curve", 1))
    with pytest.raises(ForgeError):
        ProjectedCurveReferenceIR(-1)
    with pytest.raises(ForgeError):
        replace(target, plane=Plane.XZ)
    with pytest.raises(ForgeError):
        replace(target, projections=(projection, projection))
    point = SketchReferenceIR("center", 0)
    for kind, operands in (
        ("point_on_curve", (point, ProjectedCurveReferenceIR(1))),
        ("point_on_curve", (ProjectedCurveReferenceIR(0), point)),
        ("coincident", (point, ProjectedCurveReferenceIR(0))),
    ):
        constraint = SketchGeometricConstraintIR(kind, operands)
        with pytest.raises(ForgeError):
            constraint.validate(target)


@pytest.mark.verifies("VER-SKPROJ-INTENT", id="TEST-SKPROJ-SCOPE")
def test_projection_rejects_transformed_source_and_dimension_roles():
    """Given: An authored source and a projected reference.
    When: Transform the source or use projected geometry as driving geometry.
    Then: Refuse those combinations at the neutral contract.
    """
    original = SketchIR("Source", Plane.XY, (Circle2DIR(10),))
    source = Shape3DIR(ExtrudeIR(original, 2))
    reference = SketchReferenceIR("curve", 0)
    for invalid in (
        replace(source, position=(1, 0, 0)),
        Shape3DIR(ExtrudeIR(replace(original, offset=1), 2)),
        Shape3DIR(ExtrudeIR(original.entities[0], 2)),
        Shape3DIR(ExtrudeIR(SketchIR("Arc", Plane.XY, (_contour(),)), 2)),
    ):
        with pytest.raises(ForgeError):
            SketchProjectionIR(invalid, reference)
    with pytest.raises(ForgeError):
        SketchLengthDimensionIR(ProjectedCurveReferenceIR(0), "radius", 2)
    with pytest.raises(ForgeError):
        SketchIR(
            "Target",
            Plane.XY,
            (Circle2DIR(4),),
            projections=(SketchProjectionIR(source, reference),),
            dimensions=SketchDimensionsIR(
                (0,),
                (ProjectedCurveReferenceIR(0),),
                (SketchLengthDimensionIR(reference, "radius", 2),),
            ),
        )


def test_driving_dimension_owns_target_and_conflict_category():
    """Given: A length and angular driving dimension on the same straight curve.
    When: Inspect the original operands and owner-specific conflict keys.
    Then: Preserve the target identity, distinct categories and authored units.
    """
    target = SketchReferenceIR("curve", 0, 1)
    size = SketchLengthDimensionIR(target, "length", 10)
    angle = SketchAngleDimensionIR(target, "angle", 45)
    sketch = SketchIR("Section", Plane.XY, (_contour(),))
    assert size.operands().by_role("target")[0] is target
    assert angle.operands().by_role("target")[0] is target
    assert size.validate_target(sketch) == "length"
    assert angle.validate_target(sketch) == "angle"
    assert (size.unit(), angle.unit()) == ("mm", "deg")


def test_independent_dimension_uses_generic_owner_conflict_validation():
    """Given: A neutral relationship with its own owner-local conflict category.
    When: Add it to the existing relationship collection and repeat its target.
    Then: Retain the exact object and reject conflicting membership generically.
    """

    @dataclass(frozen=True)
    class IndependentDimension(SketchDimensionIR):
        target: SketchReferenceIR
        value: ScalarValue
        kind: str = "independent"

        def unit(self):
            return "mm"

        def validate_target(self, sketch):
            resolve_sketch_reference(sketch, self.target)
            return self.kind

        def to_dict(self):
            return {"kind": self.kind, "target": self.target.to_dict()}

    target = SketchReferenceIR("curve", 0)
    dimension = IndependentDimension(target, 10)
    relations = SketchDimensionsIR(
        (0,), (SketchReferenceIR("center", 0),), (dimension,)
    )
    sketch = SketchIR("Owner", Plane.XY, (Circle2DIR(10),), dimensions=relations)
    assert sketch.dimensions is relations
    assert relations.dimensions[0] is dimension
    assert dimension.operands().by_role("target")[0] is target
    with pytest.raises(ForgeError, match="Duplicate or conflicting"):
        replace(
            sketch, dimensions=replace(relations, dimensions=(dimension, dimension))
        )


def test_related_seed_values_retain_original_geometry_and_expressions():
    """Given: Original circle, closed contour and open three-point arc geometry.
    When: Inspect the coordinates each source contributes as solver seeds.
    Then: Preserve the original expression and the authored coordinate order.
    """
    diameter = ParameterIR("diameter_mm", LiteralIR(10), "mm")
    circle = Circle2DIR(diameter, (3, 4))
    assert circle.solver_seed_values()[:2] == (3, 4)
    assert circle.solver_seed_values()[2] is diameter
    contour = _contour()
    assert contour.solver_seed_values() == (0, 0, 10, 0, 0, 10, 7, 7)
    arc = ArcThroughSegmentIR("arc", (7, 7))
    chain = PathIR(
        (
            PathVertexIR((10, 0)),
            PathVertexIR((0, 10)),
        ),
        (arc,),
        closed=False,
    )
    assert chain.solver_seed_values() == (10, 0, 0, 10, 7, 7)
    assert arc.solver_seed_values() is arc.through


def test_unsupported_seed_uses_existing_closed_entity_default():
    """Given: A closed profile outside the supported related-sketch seed scope.
    When: Validate its seed values and attempt a related sketch.
    Then: Refuse seed admission without adding solver behavior.
    """
    rectangle = Rectangle2DIR(10, 6)
    with pytest.raises(ForgeError, match="Unsupported related sketch seed"):
        rectangle.solver_seed_values()
    relations = SketchDimensionsIR(
        (0,),
        (SketchReferenceIR("vertex", 0, 0),),
        (SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "length", 10),),
    )
    with pytest.raises(ForgeError, match="Unsupported related sketch seed") as caught:
        SketchIR("Owner", Plane.XY, (rectangle,), dimensions=relations)
    assert caught.value.code == "INVALID_SKETCH_DIMENSION"


def test_projection_operands_retain_exact_source_curve_and_serialization():
    """Given: A direct extrusion of an original straight contour member.
    When: Inspect the projection operation and resolve its curve address.
    Then: Retain the exact source, member identity and construction payload.
    """
    contour = _contour()
    sketch = SketchIR("Source", Plane.XY, (contour,))
    source = Shape3DIR(ExtrudeIR(sketch, 5))
    reference = SketchReferenceIR("curve", 0, 1)
    projection = SketchProjectionIR(source, reference)
    assert projection.operands().by_role("source")[0] is source
    assert projection.operands().by_role("reference")[0] is reference
    assert resolve_sketch_curve(projection.sketch, reference) is contour.segments[1]
    assert projection.curve_kind() == "line"
    assert projection.to_dict() == {
        "source": source.to_dict(),
        "reference": reference.to_dict(),
        "construction": True,
    }


def test_sketch_relationships_share_authored_curve_classification():
    """Check size, angle and constraint eligibility on original curve objects.

    Given: Original straight, circular, three-point, ellipse and tangent curves.
    When: Validate size, angle, horizontal and point-on-curve relationships.
    Then: Admit only their original compatible curve families and preserve
          the exact resolved curve identity and unsupported diagnostics.
    """
    contour = _contour()
    closed = SketchIR("Contour", Plane.XY, (contour,))
    circle = Circle2DIR(10)
    ellipse = Ellipse2DIR(10, 6)
    tangent = TangentArcSegmentIR("tangent")
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((10, 0)),
            PathVertexIR((15, 5)),
        ),
        (LineSegmentIR("lead"), tangent),
        closed=False,
    )
    cases = (
        (
            closed,
            SketchReferenceIR("curve", 0, 1),
            contour.segments[1],
            ("length", "angle", "horizontal", "point_on_curve"),
        ),
        (
            closed,
            SketchReferenceIR("curve", 0, 0),
            contour.segments[0],
            ("radius", "diameter", "sweep", "point_on_curve"),
        ),
        (
            SketchIR("Circle", Plane.XY, (circle,)),
            SketchReferenceIR("curve", 0),
            circle,
            ("radius", "diameter", "point_on_curve"),
        ),
        (
            SketchIR("Ellipse", Plane.XY, (ellipse,)),
            SketchReferenceIR("curve", 0),
            ellipse,
            (),
        ),
        (
            SketchIR("Tangent", Plane.XY, (chain,)),
            SketchReferenceIR("curve", 0, 1),
            tangent,
            (),
        ),
    )
    for sketch, target, original, allowed in cases:
        assert resolve_sketch_curve(sketch, target) is original
        for kind in ("length", "radius", "diameter"):
            dimension = SketchLengthDimensionIR(target, kind, 10)
            if kind in allowed:
                expected = "length" if kind == "length" else "circular_size"
                assert dimension.validate_target(sketch) == expected
            else:
                with pytest.raises(ForgeError, match="incompatible"):
                    dimension.validate_target(sketch)
        for kind in ("angle", "sweep"):
            dimension = SketchAngleDimensionIR(target, kind, 90)
            if kind in allowed:
                assert dimension.validate_target(sketch) == kind
            else:
                with pytest.raises(ForgeError, match="incompatible"):
                    dimension.validate_target(sketch)
        for constraint in (
            SketchGeometricConstraintIR("horizontal", (target,)),
            SketchGeometricConstraintIR(
                "point_on_curve", (SketchReferenceIR("origin"), target)
            ),
        ):
            if constraint.kind in allowed:
                constraint.validate(sketch)
            else:
                with pytest.raises(ForgeError, match="Incompatible"):
                    constraint.validate(sketch)


@pytest.mark.parametrize(
    "kind, references, serialized",
    [
        (
            "horizontal",
            (SketchReferenceIR("curve", 0, 1),),
            [{"kind": "curve", "entity": 0, "member": 1}],
        ),
        (
            "coincident",
            (SketchReferenceIR("vertex", 0, 0), SketchReferenceIR("origin")),
            [{"kind": "vertex", "entity": 0, "member": 0}, {"kind": "origin"}],
        ),
        (
            "point_on_curve",
            (SketchReferenceIR("center", 0), ProjectedCurveReferenceIR(1)),
            [{"kind": "center", "entity": 0}, {"kind": "projected_curve", "index": 1}],
        ),
    ],
)
def test_constraint_uses_common_operand_contract(kind, references, serialized):
    """Given: Unary, paired and projected geometric constraint addresses.
    When: Inspect the operation operands and serialized relationship.
    Then: Preserve the original ordered references and existing wire layout.
    """
    constraint = SketchGeometricConstraintIR(kind, references)
    assert constraint.references is references
    operands = constraint.operands().by_role("reference")
    assert len(operands) == len(references)
    assert all(a is b for a, b in zip(operands, references, strict=True))
    assert constraint.to_dict() == {"kind": kind, "operands": serialized}
