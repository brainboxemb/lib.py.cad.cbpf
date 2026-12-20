"""Check exact driving dimension binding and fail-closed response validation."""

from dataclasses import dataclass, replace

import pytest

from cbpf.backend.solidcraft.commands.sketch import SketchPairConstraintCommand
from cbpf.backend.solidcraft.sketch_dimensions import (
    bind_relationships,
    bind_seed_topology,
    observe_arc_order,
    verify_arc_constraints,
    verify_constraint,
    verify_coordinate_positions,
    verify_dimension,
)
from cbpf.backend.solidcraft.sketch_projection import (
    bind_projection,
    observe_projection,
    verify_projections,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.ir import ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.open_path import OpenChainIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
)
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
    resolve_sketch_reference,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


def _circles():
    first = Circle2DIR(10, (3, 4))
    second = Circle2DIR(10, (30, 40))
    parameter = ParameterIR("radius", LiteralIR(7), "mm")
    return SketchIR(
        "Circles",
        Plane.XY,
        (first, second),
        dimensions=SketchDimensionsIR(
            (0, 1),
            (SketchReferenceIR("center", 0), SketchReferenceIR("center", 1)),
            (
                SketchLengthDimensionIR(
                    SketchReferenceIR("curve", 1), "radius", parameter
                ),
                SketchLengthDimensionIR(SketchReferenceIR("curve", 0), "diameter", 10),
            ),
        ),
    )


@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-BIND")
def test_observed_curve_binding():
    """Given: Two round sources with different opaque backend curve identities.
    When: Bind anchors and dimensions in the opposite order to source creation.
    Then: The commands select the exact source, never an inferred ID or first curve.
    """
    anchors, commands, _ = bind_relationships(_circles(), [["opaqueA"], ["opaqueB"]])
    assert anchors.to_dict() == {
        "command": "sketch.constraint.fix",
        "params": {"entities": ["opaqueA.center", "opaqueB.center"], "fixed": True},
    }
    assert [command.to_dict() for command in commands] == [
        {
            "command": "sketch.dimension",
            "params": {
                "entities": ["opaqueB"],
                "type": "radius",
                "value": "radius",
                "scale_sketch": False,
            },
        },
        {
            "command": "sketch.dimension",
            "params": {
                "entities": ["opaqueA"],
                "type": "diameter",
                "value": 10,
                "scale_sketch": False,
            },
        },
    ]


@pytest.mark.parametrize(
    "boundaries",
    [
        [],
        [["a"]],
        [["a"], ["a"]],
        [[""], ["b"]],
        [["a", "x"], ["b"]],
    ],
)
@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-BIND-INVALID")
def test_missing_or_reused_curves(boundaries):
    """Given: Missing, malformed or reused observed identities.
    When: Bind a related sketch.
    Then: Refuse before a relationship command can target the wrong curve.
    """
    with pytest.raises(ForgeError, match="observed dimension"):
        bind_relationships(_circles(), boundaries)


@pytest.mark.parametrize(
    "change",
    [
        {"param": None},
        {"param": ""},
        {"expression": "7 mm"},
        {"unit": "deg"},
        {"type": "LinearDimension"},
        {"measured": 5},
        {"measured": True},
        {"measured": float("nan")},
        {"driven": True},
        {"redundant": True},
        {"sketch": {"solved": False, "dof": 0}},
        {"sketch": {"solved": True, "dof": -1}},
        {"sketch": {"solved": True, "dof": False}},
    ],
)
@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-BIND-RESPONSE")
def test_bad_driving_reply(change):
    """Given: A requested parameter-driven radius and a contradictory engine reply.
    When: Validate evidence for the dimension.
    Then: Refuse the reply rather than accepting a driven or substituted value.
    """
    sketch = _circles()
    _, commands, _ = bind_relationships(sketch, [["a"], ["b"]])
    dim = sketch.dimensions.dimensions[0]
    reply = {
        "param": "d17",
        "expression": "radius",
        "type": "RadialDimension",
        "measured": 7,
        "unit": "mm",
        "sketch": {"solved": True, "dof": 1},
    }
    assert verify_dimension(dim, commands[0], reply) == "d17"
    with pytest.raises(ForgeError):
        verify_dimension(dim, commands[0], {**reply, **change})


@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-DRAW-MODE")
def test_seed_inference_is_disabled_only_when_explicitly_requested():
    """Given: The same contour as explicit coordinates and as a related seed.
    When: Translate both through the existing sketch translator.
    Then: Only the related seed suppresses inferred line constraints.
    """
    path = PathIR(
        (
            PathVertexIR((2, 3), "a"),
            PathVertexIR((12, 3), "b"),
            PathVertexIR((12, 13), "c"),
        ),
        (LineSegmentIR("floor"), LineSegmentIR("side"), LineSegmentIR("diagonal")),
    )
    old = SketchIR("Profile", Plane.XY, (path,))
    sketch = replace(
        old,
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (SketchAngleDimensionIR(SketchReferenceIR("curve", 0, 0), "angle", 0),),
        ),
    )
    previous = SketchTranslator().translate(old)[1].to_dict()
    related = SketchTranslator().translate(sketch)[1].to_dict()
    assert related == {
        **previous,
        "params": {**previous["params"], "infer": False, "connect": False},
    }
    anchors, commands, _ = bind_relationships(sketch, [["alpha", "beta", "gamma"]])
    assert anchors.points == ("alpha.start",)
    assert commands[0].curve == "alpha"


@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-SEED-TOPOLOGY")
def test_arc_seed_joins_only_observed_authored_endpoints():
    """Given: A closed two-curve seed whose arc center is at the origin.
    When: Bind its drawing runs to the returned curve identities.
    Then: Disable proximity joins and explicitly share the two vertices.
    """
    path = PathIR(
        (PathVertexIR((10, 0), "a"), PathVertexIR((0, 10), "b")),
        (ArcThroughSegmentIR("arc", (7, 7)), LineSegmentIR("chord")),
    )
    sketch = SketchIR(
        "Arc",
        Plane.XY,
        (path,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 0), "radius", 10),),
        ),
    )
    _, arc, line, _ = SketchTranslator().translate(sketch)
    assert bind_seed_topology(sketch, arc, [[]]).to_dict() == {
        "command": "sketch.arc.three_point",
        "params": {
            "start": [10, 0],
            "end": [0, 10],
            "through": [7, 7],
            "connect": False,
        },
    }
    assert bind_seed_topology(sketch, line, [["opaque_arc"]]).to_dict() == {
        "command": "sketch.line",
        "params": {
            "points": ["opaque_arc.end", "opaque_arc.start"],
            "closed": False,
            "connect": False,
            "infer": False,
        },
    }


@pytest.mark.verifies("VER-SKDIM-BIND", id="TEST-SKDIM-ARC-ORDER")
def test_observed_reversed_arc_roles():
    """Given: A backend arc whose geometric order reverses the authored order.
    When: Bind the arc and its closing chord.
    Then: Use the observed reversed endpoint aliases for both joins and anchors.
    """
    path = PathIR(
        (PathVertexIR((10, 0), "a"), PathVertexIR((0, -10), "b")),
        (ArcThroughSegmentIR("arc", (7, -7)), LineSegmentIR("chord")),
    )
    sketch = SketchIR(
        "Arc",
        Plane.XY,
        (path,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 0),),
            (SketchLengthDimensionIR(SketchReferenceIR("curve", 0, 0), "radius", 10),),
        ),
    )
    _, arc, line, _ = SketchTranslator().translate(sketch)
    inspected = {
        "curves": [
            {
                "id": "opaque_arc",
                "type": "arc",
                "start_at": [0, -10],
                "end_at": [10, 0],
            }
        ]
    }
    assert observe_arc_order(arc, "opaque_arc", inspected)
    refs = {"opaque_arc"}
    bound = bind_seed_topology(sketch, line, [["opaque_arc"]], refs)
    assert bound.to_dict()["params"]["points"] == [
        "opaque_arc.start",
        "opaque_arc.end",
    ]
    anchor, _, _ = bind_relationships(sketch, [["opaque_arc", "opaque_line"]], refs)
    assert anchor.points == ("opaque_arc.end",)
    with pytest.raises(ForgeError, match="endpoint roles"):
        observe_arc_order(
            arc,
            "opaque_arc",
            {"curves": [{**inspected["curves"][0], "end_at": [1, 2]}]},
        )


@pytest.mark.verifies("VER-SKREL-BIND", id="TEST-SKREL-BIND")
def test_geometric_binding_uses_observed_references():
    """Given: Round sources with opaque curve identities.
    When: Bind center alignment and equality.
    Then: Select the exact center, origin and pair with redundancy refusal.
    """
    sketch = _circles()
    relations = replace(
        sketch.dimensions,
        constraints=(
            SketchGeometricConstraintIR(
                "vertical",
                (SketchReferenceIR("center", 1), SketchReferenceIR("origin")),
            ),
            SketchGeometricConstraintIR(
                "equal",
                (SketchReferenceIR("curve", 0), SketchReferenceIR("curve", 1)),
            ),
        ),
    )
    sketch = replace(sketch, dimensions=relations)
    _, _, commands = bind_relationships(sketch, [["opaqueA"], ["opaqueB"]])
    assert [command.to_dict() for command in commands] == [
        {
            "command": "sketch.constraint.horizontal_vertical",
            "params": {
                "mode": "vertical",
                "points": ["opaqueB.center", "origin"],
                "if_redundant": "refuse",
            },
        },
        {
            "command": "sketch.constraint.equal",
            "params": {"a": "opaqueA", "b": "opaqueB", "if_redundant": "refuse"},
        },
    ]


@pytest.mark.parametrize(
    "change",
    [
        {"constraint": ""},
        {"constraint": None},
        {"redundant": True},
        {"existing": True},
        {"point": "merged"},
        {"constraints": ["a", "b"]},
        {"sketch": {"solved": False, "dof": 0}},
        {"sketch": {"solved": True, "dof": -1}},
        {"sketch": {"solved": True, "dof": False}},
    ],
)
@pytest.mark.verifies("VER-SKREL-BIND", id="TEST-SKREL-REPLY")
def test_geometric_reply_must_prove_new_constraint(change):
    """Given: A claimed explicit geometric constraint with invalid evidence.
    When: Validate the result.
    Then: Reject missing, redundant, merged or unsolved outcomes.
    """
    reply = {"constraint": "opaque", "sketch": {"solved": True, "dof": 1}}
    assert verify_constraint(reply) == "opaque"
    with pytest.raises(ForgeError):
        verify_constraint({**reply, **change})


def _coordinate_sketch():
    end = SketchReferenceIR("vertex", 0, member=1)
    return SketchIR(
        "Coordinate",
        Plane.XY,
        (
            PathIR(
                (PathVertexIR((0, 0)), PathVertexIR((11, 7)),),
                (LineSegmentIR("line"),),
                closed=False,
            ),
        ),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, member=0),),
            (
                SketchCoordinateDimensionIR(end, "x", 12),
                SketchCoordinateDimensionIR(end, "y", 8),
            ),
        ),
    )


@pytest.mark.verifies("VER-SKCOORD-BIND", id="TEST-SKCOORD-BIND")
def test_coordinate_command_binding():
    """Given: A terminal point with two driving coordinate dimensions.
    When: Bind the observed line identity.
    Then: Use its exact end alias, origin and explicit axis without scaling.
    """
    sketch = _coordinate_sketch()
    _, commands, _ = bind_relationships(sketch, [["opaque"]])
    assert [command.to_dict() for command in commands] == [
        {
            "command": "sketch.dimension",
            "params": {
                "entities": ["origin", "opaque.end"],
                "type": "horizontal",
                "value": 12,
                "scale_sketch": False,
            },
        },
        {
            "command": "sketch.dimension",
            "params": {
                "entities": ["origin", "opaque.end"],
                "type": "vertical",
                "value": 8,
                "scale_sketch": False,
            },
        },
    ]


@pytest.mark.parametrize(
    "point,member,at",
    [
        ("p9", "p9", [-12, 8]),
        ("p9", "p9", [12, -8]),
        ("other", "p9", [12, 8]),
        ("p9", "p9", [12, float("nan")]),
        ("p9", "p9", [True, 8]),
    ],
)
@pytest.mark.verifies("VER-SKCOORD-BIND", id="TEST-SKCOORD-SIDE")
def test_wrong_or_missing_coordinate_observation(point, member, at):
    """Given: An apparent dimension magnitude and contradictory point evidence.
    When: Verify the final sketch against its exact authored coordinates.
    Then: Reject the wrong side, missing identity or invalid numbers.
    """
    sketch = _coordinate_sketch()
    _, commands, _ = bind_relationships(sketch, [["opaque"]])
    good = {
        "curves": [{"id": "opaque", "end": "p9", "end_at": [12, 8]}],
        "points": [{"id": "p9", "at": [12, 8]}],
    }
    verify_coordinate_positions(sketch.dimensions.dimensions, commands, good)
    bad = {
        "curves": [{"id": "opaque", "end": member, "end_at": at}],
        "points": [{"id": point, "at": at}],
    }
    with pytest.raises(ForgeError):
        verify_coordinate_positions(sketch.dimensions.dimensions, commands, bad)


@pytest.mark.verifies("VER-SKCOORD-BIND", id="TEST-SKCOORD-REVERSED-ARC")
def test_coordinate_binding_uses_authored_arc_endpoint_order():
    """Given: A closed arc whose reported endpoints are reversed.
    When: Bind a coordinate on its authored first vertex.
    Then: Use the actual reversed member alias rather than a guessed start.
    """
    path = PathIR(
        (PathVertexIR((10, 0), "a"), PathVertexIR((0, -10), "b")),
        (ArcThroughSegmentIR("arc", (7, -7)), LineSegmentIR("chord")),
    )
    sketch = SketchIR(
        "CoordinateArc",
        Plane.XY,
        (path,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, 1),),
            (SketchCoordinateDimensionIR(SketchReferenceIR("vertex", 0, 0), "x", 10),),
        ),
    )
    _, commands, _ = bind_relationships(sketch, [["arcID", "lineID"]], {"arcID"})
    assert commands[0].to_dict()["params"]["entities"] == ["origin", "arcID.end"]


@pytest.mark.verifies("VER-SKARC-BIND", id="TEST-SKARC-POINT-CURVE")
def test_point_on_curve_preserves_typed_intent():
    """Given: A center explicitly held on another round curve.
    When: Bind the command and inspect the new constraint.
    Then: Use exact operands and refuse ordinary point coincidence evidence.
    """
    sketch = _circles()
    relations = replace(
        sketch.dimensions,
        constraints=(
            SketchGeometricConstraintIR(
                "point_on_curve",
                (SketchReferenceIR("center", 1), SketchReferenceIR("curve", 0)),
            ),
        ),
    )
    sketch = replace(sketch, dimensions=relations)
    _, _, (command,) = bind_relationships(sketch, [["a"], ["b"]])
    assert command.to_dict() == {
        "command": "sketch.constraint.coincident",
        "params": {"a": "b.center", "b": "a", "if_redundant": "refuse"},
    }
    inspected = {
        "curves": [{"id": "a"}, {"id": "b", "center": "p7"}],
        "points": [{"id": "origin"}, {"id": "p7"}],
        "constraints": [{"id": "k9", "type": "point_on_curve", "p": 1, "c": 0}],
    }
    verify_arc_constraints({"k9": command}, inspected)
    for change in (
        {"type": "coincident"},
        {"p": 0},
        {"c": 1},
        {"c": False},
        {"p": 5},
        {"id": "other"},
    ):
        with pytest.raises(ForgeError):
            verify_arc_constraints(
                {"k9": command},
                {
                    **inspected,
                    "constraints": [{**inspected["constraints"][0], **change}],
                },
            )


@pytest.mark.verifies("VER-SKARC-BIND", id="TEST-SKARC-TANGENT-OPERANDS")
def test_tangent_requires_observed_curve_pair():
    """Given: A tangent between exact opaque curve identities.
    When: Inspect the stored solver constraint indices.
    Then: Accept either pair order but refuse substituted or malformed operands.
    """
    command = SketchPairConstraintCommand("tangent", "arc", "line")
    inspected = {
        "curves": [{"id": "unrelated"}, {"id": "line"}, {"id": "arc"}],
        "constraints": [{"id": "k7", "type": "tangent", "a": 2, "b": 1}],
    }
    verify_arc_constraints({"k7": command}, inspected)
    verify_arc_constraints(
        {"k7": command},
        {**inspected, "constraints": [{"id": "k7", "type": "tangent", "a": 1, "b": 2}]},
    )
    for change in ({"a": 0}, {"b": 2}, {"b": True}, {"a": 99}):
        with pytest.raises(ForgeError):
            verify_arc_constraints(
                {"k7": command},
                {
                    **inspected,
                    "constraints": [{**inspected["constraints"][0], **change}],
                },
            )
    with pytest.raises(ForgeError):
        verify_arc_constraints(
            {"k7": command},
            {**inspected, "curves": [*inspected["curves"], {"id": "arc"}]},
        )


@pytest.mark.verifies("VER-SKPATH-BIND", id="TEST-SKPATH-OPEN-BIND")
def test_open_arc_observed_continuation():
    """Given: A mixed open path containing a reversed observed arc.
    When: Bind the adjacent drawing commands.
    Then: Join only the actual shared endpoint; never close the path.
    """
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((10, 0)),
            PathVertexIR((15, -5)),
            PathVertexIR((15, -15)),
        ),
        (
            LineSegmentIR("lead"),
            ArcThroughSegmentIR("arc", (13, -1)),
            LineSegmentIR("tail"),
        ),
        closed=False,
    )
    sketch = SketchIR(
        "OpenArc",
        Plane.XY,
        (chain,),
        dimensions=SketchDimensionsIR(
            (0,),
            (SketchReferenceIR("vertex", 0, member=0),),
            (
                SketchLengthDimensionIR(
                    SketchReferenceIR("curve", 0, member=1), "radius", 5
                ),
            ),
        ),
    )
    _, first, arc, tail, _ = SketchTranslator().translate(sketch)
    assert first.to_dict()["params"]["connect"] is False
    bound = bind_seed_topology(sketch, arc, [["first"]])
    assert bound.to_dict()["params"]["start"] == "first.end"
    assert bound.to_dict()["params"]["end"] == [15, -5]
    assert bound.to_dict()["params"]["connect"] is False
    bound = bind_seed_topology(sketch, tail, [["first", "arc"]], {"arc"})
    assert bound.to_dict()["params"]["points"] == ["arc.start", [15, -15]]


def _projection_model():
    source = Shape3DIR(ExtrudeIR(SketchIR("Source", Plane.XY, (Circle2DIR(10),)), 2))
    projection = SketchProjectionIR(source, SketchReferenceIR("curve", 0))
    target = SketchIR(
        "Target",
        Plane.XY,
        (Circle2DIR(4, (5, 0)),),
        projections=(projection,),
        dimensions=SketchDimensionsIR(
            (0,),
            (),
            (),
            (
                SketchGeometricConstraintIR(
                    "point_on_curve",
                    (SketchReferenceIR("center", 0), ProjectedCurveReferenceIR(0)),
                ),
            ),
        ),
    )
    return source, Shape3DIR(ExtrudeIR(target, -3)), target


@pytest.mark.verifies("VER-SKPROJ-BIND", id="TEST-SKPROJ-PLAN")
def test_projection_requires_exact_earlier_root():
    """Given: Two independent extrusion roots with a directed projection.
    When: Translate valid, reversed, missing and merely equal sources.
    Then: Only the exact earlier root is bound, without consuming it.
    """
    source, target, _ = _projection_model()
    commands, roots = ShapeTranslator().plan_model(ModelIR((source, target)))
    assert len(commands) == 2 and roots == (0, 1)
    assert commands[0].projection_sources == ()
    assert commands[1].projection_sources == (0,)
    assert commands[1].target is None and commands[1].tool is None
    for objects in (
        (target, source),
        (target,),
        (replace(source), target),
        (source, replace(target, position=(1, 0, 0))),
    ):
        with pytest.raises(ForgeError):
            ShapeTranslator().plan_model(ModelIR(objects))


@pytest.mark.verifies("VER-SKPROJ-BIND", id="TEST-SKPROJ-OBSERVE")
def test_projection_command_and_inspection_are_exact():
    """Given: Opaque source, linked curve and point identities.
    When: Bind and inspect the new construction projection.
    Then: Reject wrong source, lost links and material profile membership.
    """
    _, _, target = _projection_model()
    command = bind_projection(target.projections[0], 17, (("sourceCurve",),))
    assert command.to_dict() == {
        "command": "sketch.project",
        "params": {
            "refs": [{"sketch": 17, "curve": "sourceCurve"}],
            "projection_link": True,
            "construction": True,
            "strict_occurrence_references": True,
        },
    }
    reply = {"links": [{"link": "link", "curves": ["projected"], "points": ["p"]}]}
    observed = observe_projection(command, reply)
    link = {
        "id": "link",
        "kind": "project",
        "source": {"type": "sketch_curve", "sketch": 17, "curve": "sourceCurve"},
    }
    curve = {
        "id": "projected",
        "type": "circle",
        "center": "p",
        "link": "link",
        "construction": True,
        "fixed": True,
        "fully_constrained": True,
    }
    inspected = {
        "links": [link],
        "curves": [curve],
        "points": [{"id": "p", "link": "link", "fixed": True}],
        "profiles": [{"curves": ["own"], "holes": []}],
    }
    verify_projections((observed,), inspected)
    for change in (
        {"links": [{**link, "lost": True}]},
        {"links": [{**link, "frozen": True}]},
        {"links": [{**link, "source": {**link["source"], "curve": "other"}}]},
        {"curves": [{**curve, "construction": False}]},
        {"curves": [{**curve, "center": []}]},
        {"profiles": [{"curves": ["own"], "holes": [["projected"]]}]},
        {"profiles": [{"curves": ["own"], "holes": None}]},
        {"points": []},
    ):
        with pytest.raises(ForgeError):
            verify_projections((observed,), {**inspected, **change})
    with pytest.raises(ForgeError):
        observe_projection(command, {**reply, "already_projected": ["link"]})
    with pytest.raises(ForgeError):
        bind_projection(target.projections[0], 17, ((),))
    _, _, (constraint,) = bind_relationships(
        target, [["own"]], projected=("projected",)
    )
    assert constraint.a == "own.center" and constraint.b == "projected"
    for projected in ((), ("own",), ("",)):
        with pytest.raises(ForgeError):
            bind_relationships(target, [["own"]], projected=projected)
    with pytest.raises(ForgeError, match="Missing observed dimension source"):
        bind_relationships(target, [], projected=("projected",))


def test_unregistered_driving_dimension_refuses_native_binding():
    """Given: A neutral driving relationship without a SolidCraft command mapping.
    When: Bind its valid sketch owner to observed curve identities.
    Then: Refuse the unknown operation instead of inventing a dimension command.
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

    dimension = IndependentDimension(SketchReferenceIR("curve", 0), 10)
    sketch = SketchIR(
        "Owner",
        Plane.XY,
        (Circle2DIR(10),),
        dimensions=SketchDimensionsIR(
            (0,), (SketchReferenceIR("center", 0),), (dimension,)
        ),
    )
    with pytest.raises(ForgeError, match="Unsupported driving dimension binding."):
        bind_relationships(sketch, [["opaque"]])
