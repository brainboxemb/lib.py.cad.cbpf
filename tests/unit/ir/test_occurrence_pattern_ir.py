"""Neutral occurrence producers retain owner-local references."""

import pytest

from cbpf.ir import (
    BoxIR,
    ComponentIR,
    ModelIR,
    OccurrenceIR,
    OccurrencePatternIR,
    ShapeIR,
)
from cbpf.ir.component import PlacementIR
from cbpf.ir.operations.history import AuthoredOperationIR, OperandCollection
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
    part = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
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
    part = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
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
    stock = ShapeIR(BoxIR(20, 20, 20))
    tool = ShapeIR(BoxIR(2, 2, 2))
    cut = BooleanIR(stock, tool, "cut")
    seed = Circle2DIR(6)
    mirror = SketchMirrorIR(PatternSourceIR(0), "X")
    sketch = SketchIR("Owner", Plane.XY, (seed,), (mirror,))
    part = ComponentIR("Part", (stock,))
    linked = OccurrenceIR(part)

    for operation in (cut, mirror, linked):
        assert isinstance(operation, AuthoredOperationIR)
        assert isinstance(operation.operands(), OperandCollection)
    assert cut.operands().by_role("receiver")[0] is stock
    assert cut.operands().by_role("tool")[0] is tool
    assert mirror.operands().by_role("source")[0] is mirror.source
    assert sketch.operation_source(mirror) is seed
    assert linked.operands().by_role("source")[0] is part
