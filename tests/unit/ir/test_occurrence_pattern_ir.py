"""Neutral occurrence producers retain owner-local references."""

from dataclasses import dataclass

import pytest

from cbpf.backend.core.assembly import plan_assembly
from cbpf.ir import (
    BoxIR,
    ComponentIR,
    ModelIR,
    OccurrenceIR,
    OccurrencePatternIR,
    ShapeIR,
)
from cbpf.ir.component import JointIR, OccurrenceOperationIR, PlacementIR
from cbpf.ir.operations.history import (
    AuthoredOperationIR,
    OperandCollection,
    OperandReference,
)
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_pattern import PatternSourceIR, SketchMirrorIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor_frame import AnchorFrame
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


def test_component_uses_original_ordered_occurrence_operations():
    """Inspect linked copy, placement and repetition without duplicated history."""
    part = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
    at = PlacementIR(part, "at", (10, 0, 0))
    linked = OccurrenceIR(part)
    row = OccurrencePatternIR(linked, 3, 15, (1, 0, 0))
    owner = ComponentIR("Assembly", (part, at, linked, row), assembly=True)

    assert tuple(map(id, owner.operations)) == tuple(map(id, (at, linked, row)))
    assert at.operands().by_role("target")[0] is part
    assert linked.operands().by_role("source")[0] is part
    assert row.operands().by_role("source")[0] is linked
    payload = owner.to_dict()["objects"]
    assert payload[1]["target"] == 0
    assert payload[2]["source"] == 0
    assert payload[3]["source"] == 2
    plan = plan_assembly((owner,))
    assert plan.copies[0].target is linked
    assert plan.patterns[0].action is row
    assert plan.patterns[0].owner is owner


def test_joint_retains_original_occurrence_participants_and_anchor_identity():
    """Inspect exact endpoints and preserve their owner-local indices."""
    parent = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
    child = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
    anchor = AnchorFrame((0, 0, 0), (0, 0, 1), (1, 0, 0))
    joint = JointIR(parent, child, anchor, anchor, "Hinge")
    owner = ComponentIR("Assembly", (parent, child, joint), assembly=True)
    assert owner.operations[0] is joint
    assert joint.operands().by_role("parent")[0] is parent
    assert joint.operands().by_role("child")[0] is child
    assert joint.operands().by_role("parent_anchor")[0] is anchor
    assert joint.operands().by_role("child_anchor")[0] is anchor
    payload = owner.to_dict()["objects"][2]
    assert (payload["parent"], payload["child"]) == (0, 1)
    assert plan_assembly((owner,)).joints[0].action is joint


def test_solid_sketch_and_occurrence_share_the_authored_operand_contract():
    """Inspect distinct operation domains using one operand collection contract."""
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


def test_independent_occurrence_operation_is_not_silently_ignored_by_planning():
    """Exercise generic owner validation and explicit planner refusal."""

    @dataclass(frozen=True)
    class IndependentAction(OccurrenceOperationIR):
        source: ComponentIR

        def operands(self):
            return OperandCollection((OperandReference("source", self.source),))

        def validate_in_owner(self, owner, before):
            if id(self.source) not in owner.seen:
                raise ForgeError(
                    "INVALID_OCCURRENCE_SOURCE",
                    "Expected an earlier exact source.",
                    "model_definition",
                )

        def to_owner_dict(self, indices):
            return {"type": "independent_action", "source": indices[id(self.source)]}

    part = ComponentIR("Part", (ShapeIR(BoxIR(6, 4, 4)),))
    action = IndependentAction(part)
    owner = ComponentIR("Assembly", (part, action), assembly=True)
    assert owner.operations[0] is action
    assert owner.to_dict()["objects"][1] == {
        "type": "independent_action",
        "source": 0,
    }
    with pytest.raises(ForgeError, match="earlier exact source"):
        ComponentIR("Assembly", (action, part), assembly=True)
    with pytest.raises(ForgeError, match="No assembly plan") as caught:
        plan_assembly((owner,))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
