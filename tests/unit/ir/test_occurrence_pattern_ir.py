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
from cbpf.shared.diagnostics import ForgeError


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
