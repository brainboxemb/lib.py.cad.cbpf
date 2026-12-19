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
from cbpf.ir.component import PlacementIR
from cbpf.ir.operations.history import (
    OperandCollection,
    OperationCollection,
    OperationIR,
    Shape3DOperationIR,
)
from cbpf.ir.operations.profile import Boolean2DIR, ProfileMoveIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_pattern import PatternSourceIR, SketchMirrorIR
from cbpf.shared.diagnostics import ForgeError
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
    mirror = SketchMirrorIR(PatternSourceIR(0), "X")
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
        (sketch.operations, mirror, SketchMirrorIR(PatternSourceIR(0), "X")),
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
    moved = ProfileMoveIR(cut, (2, 3))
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
        "type": "profile_move",
        "source": cut.to_dict(),
        "offset": [2, 3],
    }
