"""Neutral revolve intent, owner-local offsets and applied source identity."""

import math

import pytest

from cbpf import (
    Axis,
    AxisLine,
    Box,
    Edges,
    ForgeError,
    Parameter,
    Plane,
    Polygon2D,
    Rectangle2D,
    Sketch,
    Vector,
)
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.named_edges import (
    CircularVertexPick,
    bind_named_edges,
    observe_named_edges,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.revolve import RevolveIR
from cbpf.shared.geometry.frame import Frame


@pytest.mark.verifies("VER-REVOLVE-INTENT", id="TEST-REVOLVE-INTENT")
def test_shifted_symbolic_revolve_preserves_units_and_roots():
    offset = Parameter("offset_mm", 5)
    angle = Parameter("angle_deg", 90)
    with collect_roots() as roots:
        with Sketch("Profile", plane=Plane.XZ, offset=offset) as sketch:
            Rectangle2D(10, 4).move(x=5, y=2)
        body = sketch.revolve(
            axis=AxisLine(Axis.X, origin=(0, -offset, 0)), angle=angle
        )
        assert list(roots.values()) == [body]
    model = ModelIR((body.to_ir(),))
    intent = body.to_ir().geometry
    assert isinstance(intent, RevolveIR)
    assert {p.name: p.unit for p in model.parameters} == {
        "offset_mm": "mm",
        "angle_deg": "deg",
    }
    plan = ShapeTranslator().translate(model)
    assert len(plan) == 1
    feature = plan[0].section_feature
    assert feature is not None
    assert isinstance(plan[0].command, RevolveCommand)
    assert feature.sketch_dependencies()[0] is intent.source
    command = feature.bind_sketches(plan[0].command, (7,)).to_dict()
    assert command["command"] == "solid.revolve"
    assert command["params"]["angle"] == "angle_deg"


@pytest.mark.verifies("VER-REVOLVE-INVALID", id="TEST-REVOLVE-INVALID")
def test_revolve_rejects_non_coplanar_and_ambiguous_intent():
    with Sketch(offset=5) as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    for axis in (Axis.X, Axis.Z, AxisLine(Axis.Z, origin=(0, 0, 5))):
        with pytest.raises(ForgeError):
            sketch.revolve(axis=axis)
    for angle in (0, -1, 361, True):
        with pytest.raises(ForgeError):
            sketch.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)), angle=angle)
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
        Rectangle2D(10, 4).move(x=20, y=2)
    with pytest.raises(ForgeError):
        sketch.revolve(axis=Axis.X)


@pytest.mark.parametrize("join", [False, True])
@pytest.mark.verifies("VER-REVOLVE-APPLIED-PLAN", id="TEST-REVOLVE-APPLIED-PLAN")
def test_direct_revolve_pattern_plans_one_applied_feature(join):
    body = Box(80, 10, 80, name="Base")
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    tool = sketch.revolve(axis=Axis.X)
    result = body + tool if join else body - tool
    model = result.linear_pattern(count=2, spacing=20, source=tool)
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert len(plan) == 3
    feature = plan[1].section_feature
    assert feature is not None
    assert feature.sketch_dependencies()[0] is tool.to_ir().geometry.source
    assert plan[1].pattern_source
    assert plan[1].target == 0
    assert isinstance(plan[1].command, RevolveCommand)
    assert plan[1].command.operation == ("join" if join else "cut")
    assert plan[2].target == 1


def test_revolve_and_cut_patterns_use_exact_receiver_offsets():
    """Given: A direct authored revolve join after an earlier Boolean cut.
    When: Select either exact applied operation for a pattern.
    Then: Use the same newest-first receiver offsets for cuts and joins.
    """
    base = Box(80, 10, 80)
    cutter = Box(6, 20, 6).move(x=-20)
    cut = base - cutter
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    tool = sketch.revolve(axis=Axis.X)
    joined = cut + tool
    intent = joined.to_ir()
    assert intent.geometry.is_direct_revolve_join()
    assert not (cut + tool.move(x=1)).to_ir().geometry.is_direct_revolve_join()
    assert not (cut + tool.rename("Tool")).to_ir().geometry.is_direct_revolve_join()
    history = tuple(intent.operations.snapshots(include_creation=False))
    assert len(history) == 2
    assert history[0] is intent
    assert history[1] is cut.to_ir()
    for source, expected, target in ((cutter, 1, cut), (tool, 0, joined)):
        pattern = joined.linear_pattern(source, count=2, spacing=20).to_ir().geometry
        assert pattern.operation_refs == (expected,)
        assert pattern.feature_source() is target.to_ir()
        assert pattern.to_dict()["operation_refs"] == [expected]


@pytest.mark.parametrize("rotated", [False, True])
@pytest.mark.verifies("VER-REVOLVE-POSITIONED-INTENT", id="TEST-REVOLVE-POSITIONED")
def test_positioned_principal_axis_retains_symbolic_origin(rotated):
    """The axis follows authored coordinates rather than the owner origin."""
    station = Parameter("station_mm", 8)
    lateral = Parameter("lateral_mm", 4)
    if rotated:
        plane = Plane.XZ.rotate(y=-90).move(x=3, y=lateral, z=station)
        axis = Axis.X
        expected = [3, "lateral_mm", "station_mm"]
    else:
        plane = Plane.XZ.move(x=station, y=lateral, z=3)
        axis = Axis.Z
        expected = ["station_mm", "lateral_mm", 3]
    with Sketch("Section", plane=plane) as profile:
        Rectangle2D(4, 10).move(x=2, y=5)
    body = profile.revolve(axis=axis)
    intent = body.to_ir().geometry
    assert isinstance(intent, RevolveIR)
    assert intent.axis.origin == intent.source.standard_origin()
    assert intent.axis.direction == axis.unit_vector()
    plan = ShapeTranslator().translate(ModelIR((body.to_ir(),)))
    feature = plan[0].section_feature
    assert feature is not None
    assert isinstance(plan[0].command, RevolveCommand)
    assert feature.sketch_dependencies()[0] is intent.source
    command = feature.bind_sketches(plan[0].command, (7,)).to_dict()
    assert command["params"]["axis"] == {
        "origin": expected,
        "dir": list(axis.unit_vector()),
    }
    with pytest.raises(ForgeError, match="direction"):
        profile.revolve(axis=Axis.Y)


@pytest.mark.verifies(
    "VER-REVOLVE-POSITIONED-INTENT", id="TEST-REVOLVE-POSITIONED-EXPLICIT"
)
def test_positioned_explicit_lines_and_unproven_axes():
    """Retain intentionally displaced lines and reject unproven coplanarity."""
    lateral = Parameter("lateral_mm", 4)
    other = Parameter("other_mm", 4)
    with Sketch(plane=Plane.XZ, origin=(3, lateral, 8)) as profile:
        Rectangle2D(4, 10).move(x=2, y=5)
    principal = profile.revolve(axis=Axis.Z).to_ir().geometry
    assert isinstance(principal, RevolveIR)
    assert principal.axis.origin == principal.source.standard_origin()
    explicit = (
        profile.revolve(axis=AxisLine(Vector(1, 0, 1), origin=(7, lateral, 9)))
        .to_ir()
        .geometry
    )
    assert isinstance(explicit, RevolveIR)
    assert explicit.axis.origin != principal.axis.origin
    with pytest.raises(ForgeError, match="origin"):
        profile.revolve(axis=AxisLine(Axis.Z, origin=(3, other, 8)))
    angle = Parameter("tilt_deg", 0)
    with Sketch(plane=Plane.XZ.rotate(x=angle)) as tilted:
        Rectangle2D(4, 10).move(x=2, y=5)
    with pytest.raises(ForgeError, match="fixed sketch rotation"):
        tilted.revolve(axis=Axis.Z)


@pytest.mark.verifies("VER-REVOLVE-NAMED-INTENT", id="TEST-REVOLVE-NAMED-INTENT")
def test_revolved_named_edge_intent():
    """Given: Named full-turn and partial-turn original profiles.
    When: Select a surviving vertex, a foreign vertex, or a cap.
    Then: Only the exact supported full-turn selector reaches the plan.
    """
    with Sketch() as sketch:
        profile = Polygon2D(
            [("a", (0, 2)), ("b", (10, 2)), ("c", (10, 5)), ("d", (0, 5))]
        )
    body = sketch.revolve(axis=Axis.X)
    assert body.vertices["c"].source is profile.vertices["c"].source
    result = body.chamfer(1, edges=Edges.from_vertices(body.vertices["c"]))
    plan = ShapeTranslator().translate(ModelIR((result.to_ir(),)))
    assert plan[-1].named_source == 0
    assert plan[-1].named_picks[0].axis_direction == (1, 0, 0)
    other = Polygon2D([("a", (0, 2)), ("b", (10, 2)), ("c", (10, 5)), ("d", (0, 5))])
    with pytest.raises(ForgeError):
        body.fillet(1, edges=Edges.from_vertices(other.vertices["c"]))
    with pytest.raises(ForgeError):
        body.fillet(1, edges=Edges.from_vertices("missing"))
    for selector in (Edges.from_profile("a"), Edges.between("a", "c")):
        with pytest.raises(ForgeError):
            invalid = body.fillet(1, edges=selector)
            ShapeTranslator().translate(ModelIR((invalid.to_ir(),)))
    partial = sketch.revolve(axis=Axis.X, angle=180)
    with pytest.raises(ForgeError):
        invalid = partial.fillet(1, edges=Edges.from_vertices("c"))
        ShapeTranslator().translate(ModelIR((invalid.to_ir(),)))


@pytest.mark.verifies("VER-REVOLVE-RING-REFUSAL", id="TEST-REVOLVE-RING-REFUSAL")
def test_circular_mapping_requires_a_unique_surviving_ring():
    """Given: A named vertex and observed inner and outer concentric rings.
    When: Bind the outer ring and then remove, duplicate or interrupt it.
    Then: Reject unavailable identity and vertices on the revolution axis.
    """
    pick = CircularVertexPick("outer", "vertex", "a", "b", (0, 0, 0), (1, 0, 0))
    bindings = {"a": "l1", "b": "l2"}
    sketch = {
        "plane": {
            "origin": [0, 0, 0],
            "x_dir": [1, 0, 0],
            "y_dir": [0, 1, 0],
        },
        "curves": [
            {
                "id": "l1",
                "type": "line",
                "start": 1,
                "end": 2,
                "start_at": [0, 5],
                "end_at": [10, 5],
            },
            {
                "id": "l2",
                "type": "line",
                "start": 3,
                "end": 1,
                "start_at": [0, 2],
                "end_at": [0, 5],
            },
        ],
    }
    faces = [{"name": name, "exact": True} for name in ("outer", "inner", "cap")]
    outer = {
        "name": "outer|cap",
        "index": 3,
        "length": 10 * math.pi,
        "start": [0, 5, 0],
        "end": [0, 5, 0],
        "mid": [0, -5, 0],
    }
    inner = {
        "name": "inner|cap",
        "index": 4,
        "length": 4 * math.pi,
        "start": [0, 2, 0],
        "end": [0, 2, 0],
        "mid": [0, -2, 0],
    }
    picks = (pick,)
    observed = observe_named_edges(picks, bindings, sketch, [outer, inner], faces)
    assert bind_named_edges(picks, observed, [inner, outer], faces) == (3,)
    for edges in (
        [inner],
        [inner, outer, {**outer, "index": 7}],
        [inner, {**outer, "length": 5 * math.pi}],
    ):
        with pytest.raises(ForgeError, match="one surviving exact edge"):
            bind_named_edges(picks, observed, edges, faces)
    with pytest.raises(ForgeError, match="Axis vertex"):
        pick.observe(Frame(), {}, [0, 0])
