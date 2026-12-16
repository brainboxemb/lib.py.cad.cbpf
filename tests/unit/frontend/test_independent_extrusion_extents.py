"""Public authoring and neutral lowering of independent extrusion extents."""

import pytest

from cbpf import (
    Box,
    Circle2D,
    Direction,
    Faces,
    ForgeError,
    Parameter,
    Plane,
    Sketch,
    ToObject,
)
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.ir.extrude import ExtrudeIR, ToObjectIR
from cbpf.ir.scalar import scalar_value


@pytest.mark.parametrize("source", ["profile", "sketch"])
@pytest.mark.parametrize("back", [0, 4])
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN", id="TEST-SYMBOLIC-SIGNED-INTERVAL"
)
def test_symbolic_signed_interval(source, back):
    """Given: A planar profile or sketch and two independently editable lengths.
    When: Author signed bounds, including an initially zero side, and translate.
    Then: Both expressions and expected signed bounds are retained.
    """
    lower = Parameter("back_mm", back)
    upper = Parameter("front_mm", 10)
    if source == "profile":
        body = Circle2D(d=10).extrude((-lower, upper))
    else:
        with Sketch("Profile") as sketch:
            Circle2D(d=10)
        body = sketch.extrude((-lower, upper))
    intent = body.to_ir().geometry
    assert isinstance(intent, ExtrudeIR)
    assert intent.bounds() == (-back, 10)
    assert isinstance(intent.to_dict()["distance"], list)
    command = ExtrudeTranslator().translate(intent).command
    assert command.direction == "positive"
    assert command.distance == "front_mm"
    assert isinstance(command.distance2, str) and "back_mm" in command.distance2
    assert (
        command.bind_sketch(7, ()).to_dict()["params"]["distance2"] == command.distance2
    )


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN",
    id="TEST-REUSABLE-REFERENCE-AND-OFFSET-INTENT",
)
def test_reusable_reference_and_offset_intent():
    """Given: An editable plane and independent signed offset.
    When: Author a reference endpoint and translate its intent.
    Then: The selected plane and offset remain dependencies rather than fixed distances.
    """
    height = Parameter("height_mm", 20)
    extra = Parameter("extra_mm", 3)
    stop = Plane.XY.move(z=height)
    with Sketch("Profile") as sketch:
        Circle2D(d=10)
    intent = sketch.extrude((0, ToObject(stop, offset=extra))).to_ir().geometry
    assert isinstance(intent, ExtrudeIR)
    assert isinstance(intent.distance, tuple)
    assert isinstance(intent.distance[1], ToObjectIR)
    assert scalar_value(intent.distance[1].offset) == 3
    assert intent.has_reference_extent
    plan = ExtrudeTranslator().translate(intent)
    assert plan.to_plane is intent.distance[1].reference
    assert plan.command.distance is None
    assert plan.command.distance2 is None
    assert plan.command.to_offset == "extra_mm"
    with pytest.raises(ForgeError):
        intent.bounds()


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN", id="TEST-START-OFFSET-AND-FROM-OBJECT"
)
def test_start_offset_and_from_object():
    """Given: An editable start offset and a reusable plane.
    When: Author a finite shifted extrusion and a reference-start extrusion.
    Then: Travel and reference-dependent bounds remain distinct.
    """
    offset = Parameter("offset_mm", 3)
    with Sketch("Profile") as sketch:
        Circle2D(d=10)
    shifted = sketch.extrude(10, start_offset=offset).to_ir().geometry
    assert isinstance(shifted, ExtrudeIR)
    assert shifted.bounds() == (3, 13)
    command = ExtrudeTranslator().translate(shifted).command
    assert command.distance == 10
    assert command.start_offset == "offset_mm"
    reference = (
        sketch.extrude(10, start_offset=offset, from_object=Plane.XY.move(z=20))
        .to_ir()
        .geometry
    )
    assert isinstance(reference, ExtrudeIR)
    plan = ExtrudeTranslator().translate(reference)
    assert plan.from_plane is reference.from_object
    assert plan.command.distance == 10
    assert plan.command.start_offset == "offset_mm"
    with pytest.raises(ForgeError):
        reference.bounds()


@pytest.mark.parametrize("side", ["lower", "upper", "both"])
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN", id="TEST-OPEN-INTERVAL-EXACT-RECEIVER"
)
def test_open_interval_exact_receiver(side):
    """Given: An exact support body and independent alternative receiver.
    When: Author one or two open sides and attempt valid and invalid Boolean use.
    Then: The open side is primary and only exact subtraction is accepted.
    """
    stock = Box(40, 40, 20)
    other = Box(40, 40, 20)
    finite = Parameter("finite_mm", 0)
    with Sketch("Bore", plane=stock.face(Faces.TOP)) as sketch:
        Circle2D(d=10)
    bounds = {
        "lower": (None, finite),
        "upper": (-finite, None),
        "both": (None, None),
    }[side]
    tool = sketch.extrude(bounds)
    intent = tool.to_ir().geometry
    assert isinstance(intent, ExtrudeIR) and intent.is_unbounded
    plan = ExtrudeTranslator().translate(intent)
    assert plan.command.through_all
    assert plan.command.direction == ("positive" if side == "upper" else "negative")
    assert plan.command.through_all2 == (side == "both")
    if side != "both":
        assert isinstance(plan.command.distance2, str)
        assert "finite_mm" in plan.command.distance2
    assert (stock - tool).to_ir().geometry.right is tool.to_ir()
    with pytest.raises(ForgeError, match="exact support"):
        other - tool
    with pytest.raises(ForgeError, match="exact support"):
        stock + tool


@pytest.mark.parametrize(
    "kwargs",
    [
        {"distance": (None, 5)},
        {"distance": (-5, None)},
        {"distance": (-1, 2), "through_all": True},
        {"distance": (-1, 2), "to_next": True},
        {"to_next": True, "dir": Direction.BOTH},
        {"distance": 10, "to_next": True},
        {"distance": (1, 2)},
        {"distance": (-2, -1)},
        {"distance": (0, 0)},
        {"distance": (0, ToObject(Plane.XY)), "start_offset": 1},
    ],
)
@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN", id="TEST-INVALID-EXTENT-COMBINATIONS"
)
def test_invalid_extent_combinations(kwargs):
    """Given: An ordinary planar sketch and incompatible extent arguments.
    When: Attempt to author each invalid combination.
    Then: The public API rejects it at model definition.
    """
    with Sketch("Profile") as sketch:
        Circle2D(d=10)
    with pytest.raises(ForgeError):
        sketch.extrude(**kwargs)


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN",
    id="TEST-TO-NEXT-IS-ONE-SIDED-AND-NEVER-IMPLICIT-JOIN",
)
def test_to_next_is_one_sided_and_never_implicit_join():
    """Given: A one-sided To Next intent.
    When: Translate it and attempt an implicit material join.
    Then: The command retains its direction and the join is refused.
    """
    with Sketch("Profile") as sketch:
        Circle2D(d=10)
    tool = sketch.extrude(to_next=True, dir=Direction.NEGATIVE)
    intent = tool.to_ir().geometry
    assert isinstance(intent, ExtrudeIR)
    command = ExtrudeTranslator().translate(intent).command
    assert command.to_next and command.direction == "negative"
    assert command.distance is None
    with pytest.raises(ForgeError, match="exact cut receiver"):
        Box(20, 20, 20) + tool


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN", id="TEST-REFERENCE-PLANE-PARALLEL"
)
@pytest.mark.parametrize("reference", [Plane.XZ, Plane.XY.rotate(x=20)])
def test_reference_plane_must_be_parallel(reference):
    """Given: A standard XY sketch and a nonparallel reference plane.
    When: Translate the extent and validate the selected plane.
    Then: The incompatible reference plane is rejected.
    """
    with Sketch("Profile") as sketch:
        Circle2D(d=10)
    intent = sketch.extrude((0, ToObject(reference))).to_ir().geometry
    plan = ExtrudeTranslator().translate(intent)
    with pytest.raises(ForgeError, match="parallel"):
        plan.validate_reference_planes()
