"""Neutral occurrence producers retain owner-local references."""

import pytest

from cbpf.ir import (
    BoxIR,
    ComponentIR,
    ModelIR,
    OccurrenceIR,
    OccurrencePatternIR,
    Shape3DIR,
)
from cbpf.ir.component import JointIR, PlacementIR
from cbpf.ir.operations.history import (
    OperandCollection,
    OperationCollection,
    OperationIR,
    Shape3DOperationIR,
)
from cbpf.ir.operations.profile import Boolean2DIR, Move2DIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_pattern import LocalSourceIR, SketchMirrorIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor_frame import AnchorFrame
from cbpf.shared.geometry.plane import Plane


def test_neutral_pattern_can_reference_exact_linked_occurrence():
    """Given: A definition and a linked occurrence.
    When: Construct a neutral pattern of that linked source.
    Then: Preserve its identity independently of adapter capability.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
    linked = OccurrenceIR(part)
    row = OccurrencePatternIR(linked, 3, 15, (3, 4, 0))
    model = ModelIR((part, linked, row))
    assert row.source is linked
    assert row.direction == pytest.approx((0.6, 0.8, 0))
    assert model.to_dict()["objects"][2]["source"] == 1


@pytest.mark.parametrize("case", ["missing", "later", "repeated", "move", "copy"])
def test_neutral_pattern_enforces_owner_chronology(case):
    """Given: One exact source and its terminal pattern.
    When: Violate source chronology or add an incompatible later action.
    Then: Reject the invalid owner intent.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
    row = OccurrencePatternIR(part, 3, 15, (1, 0, 0))
    objects = {
        "missing": (row,),
        "later": (row, part),
        "repeated": (part, row, OccurrencePatternIR(part, 2, 10, (1, 0, 0))),
        "move": (part, row, PlacementIR(part, "at", (2, 0, 0))),
        "copy": (part, row, OccurrenceIR(part)),
    }[case]
    with pytest.raises(ForgeError) as caught:
        ModelIR(objects)
    assert caught.value.code == "INVALID_OCCURRENCE_PATTERN"


def test_solid_sketch_and_occurrence_share_the_authored_operand_contract():
    """Given: A solid Boolean, sketch copy and linked occurrence.
    When: Inspect their authored participants through the common contract.
    Then: Retain the original roles, identities and sketch-local source address.
    """
    stock = Shape3DIR(BoxIR(20, 20, 20))
    tool = Shape3DIR(BoxIR(2, 2, 2))
    cut = BooleanIR(stock, tool, "cut")
    seed = Circle2DIR(6)
    mirror = SketchMirrorIR(LocalSourceIR("entity", 0), "X")
    sketch = SketchIR("Owner", Plane.XY, (seed,), (mirror,))
    part = ComponentIR("Part", (stock,))
    linked = OccurrenceIR(part)
    body = Shape3DIR(cut)
    assembly = ComponentIR("Assembly", (part, linked), assembly=True)

    for operation in (cut, mirror, linked):
        assert isinstance(operation, OperationIR)
        assert isinstance(operation.operands(), OperandCollection)
    assert isinstance(cut, Shape3DOperationIR)
    assert not isinstance(mirror, Shape3DOperationIR)
    assert not isinstance(linked, Shape3DOperationIR)
    assert cut.operands().by_role("receiver")[0] is stock
    assert cut.operands().by_role("tool")[0] is tool
    assert mirror.operands().by_role("source")[0] is mirror.source
    assert sketch.operation_source(mirror) is seed
    assert linked.operands().by_role("source")[0] is part

    for collection, expected, equal in (
        (body.operations, cut, BooleanIR(stock, tool, "cut")),
        (sketch.operations, mirror, SketchMirrorIR(LocalSourceIR("entity", 0), "X")),
        (assembly.operations, linked, OccurrenceIR(part)),
    ):
        assert isinstance(collection, OperationCollection)
        assert tuple(collection) == collection.ordered()
        assert collection[-1] is expected
        assert collection.index_of(expected) == len(collection) - 1
        assert equal == expected and equal is not expected
        with pytest.raises(ValueError, match="one exact operation"):
            collection.index_of(equal)


def test_planar_expressions_retain_common_operation_participants():
    """Given: Two planar primitives, a Boolean expression and its displacement.
    When: Inspect the operation objects and their original participants.
    Then: Preserve source identity, semantic roles and the existing payload.
    """
    left, right = Circle2DIR(10), Circle2DIR(4)
    cut = Boolean2DIR("cut", left, right)
    moved = Move2DIR(cut, (2, 3))
    assert not isinstance(left, OperationIR)
    assert not isinstance(right, OperationIR)
    assert isinstance(cut, OperationIR)
    assert isinstance(moved, OperationIR)
    assert not isinstance(cut, Shape3DOperationIR)
    assert not isinstance(moved, Shape3DOperationIR)
    assert cut.operands().by_role("receiver")[0] is left
    assert cut.operands().by_role("tool")[0] is right
    assert moved.operands().by_role("source")[0] is cut
    assert moved.to_dict() == {
        "type": "move2d",
        "source": cut.to_dict(),
        "offset": [2, 3],
    }


def test_component_operations_keep_owner_indices_and_exact_participants():
    """Given: A linked part, its placement and repeat, and two joint endpoints.
    When: Inspect and serialize the enclosing assembly's operation collection.
    Then: Preserve action order and exact participants without copying definitions.
    """
    stock = Shape3DIR(BoxIR(6, 4, 4))
    part = ComponentIR("Part", (stock,))
    linked = OccurrenceIR(part, "Copy")
    placement = PlacementIR(linked, "move", (12, 0, 0))
    parent = ComponentIR("Parent", (Shape3DIR(BoxIR(8, 8, 4)),))
    child = ComponentIR("Child", (Shape3DIR(BoxIR(4, 4, 4)),))
    frame = AnchorFrame(origin=(0, 0, 0), z=(0, 0, 1), x=(1, 0, 0))
    joint = JointIR(parent, child, frame, frame, "Hinge")
    pattern = OccurrencePatternIR(linked, 3, 15, (1, 0, 0))
    assembly = ComponentIR(
        "Assembly",
        (part, linked, placement, parent, child, joint, pattern),
        assembly=True,
    )
    expected = (linked, placement, joint, pattern)
    assert assembly.operations.ordered() == expected
    for actual, original in zip(assembly.operations, expected, strict=True):
        assert actual is original
        assert not isinstance(actual, Shape3DOperationIR)
    assert placement.operands().by_role("target")[0] is linked
    assert pattern.operands().by_role("source")[0] is linked
    assert joint.operands().by_role("parent")[0] is parent
    assert joint.operands().by_role("child")[0] is child
    assert joint.operands().by_role("parent_anchor")[0] is frame
    assert linked.source is part and part.objects[0] is stock
    objects = assembly.to_dict()["objects"]
    assert objects[1]["source"] == 0
    assert objects[2]["target"] == 1
    assert objects[5]["parent"] == 3 and objects[5]["child"] == 4
    assert objects[6]["source"] == 1
