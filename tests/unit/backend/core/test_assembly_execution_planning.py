"""Authored copy and placement semantics are independent of native scheduling."""

from dataclasses import dataclass

import pytest

from cbpf.backend.core.assembly import plan_assembly
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceIR,
    OccurrenceOperationIR,
    OccurrencePatternIR,
    PlacementIR,
)
from cbpf.ir.operations.history import OperandCollection, OperandReference
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.pose import OwnerPoses, Pose
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor_frame import AnchorFrame


@pytest.mark.verifies("VER-OCCURRENCE-COPY-POSE", id="TEST-OCCURRENCE-COPY-POSE")
def test_copy_pose_is_snapshotted_before_later_source_motion():
    """Given: A placed and rotated component, followed by two linked copies.
    When: Plan the authored moves, including later moves of the source.
    Then: Each copy keeps its copy-time pose and independent later motion.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    at = PlacementIR(part, "at", (10, 20, 0), (0, 0, 90))
    linked = OccurrenceIR(part)
    source_move = PlacementIR(part, "move", (30, 0, 0))
    copy_of_copy = OccurrenceIR(linked)
    linked_move = PlacementIR(linked, "move", (0, 15, 0))
    plan = plan_assembly((part, at, linked, source_move, copy_of_copy, linked_move))
    result = plan.placements
    assert [id(item.target) for item in plan.copies] == [id(linked), id(copy_of_copy)]
    assert all(item.owner is None for item in plan.copies)

    assert [item.action for item in result] == [
        at,
        source_move,
        None,
        linked_move,
    ]
    assert result[2].target is copy_of_copy
    assert result[2].pose == Pose().apply(at)
    assert result[3].target is linked
    assert result[3].pose.position == (10, 35, 0)
    assert result[3].pose.rotation == result[2].pose.rotation
    assert result[1].pose.position == (40, 20, 0)


def test_nested_owner_placements_are_in_one_document_plan():
    """Given: Two nested sibling assemblies with independently linked parts.
    When: Collect placements in authored traversal order.
    Then: Retain owner-local poses, copy snapshots and exact target identities.
    """
    left = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    left_at = PlacementIR(left, "at", (-20, 0, 0))
    left_group = ComponentIR("Left", (left, left_at), assembly=True)
    group_at = PlacementIR(left_group, "at", (100, 0, 0))
    right = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    right_at = PlacementIR(right, "at", (20, 0, 0))
    copy = OccurrenceIR(right)
    right_group = ComponentIR("Right", (right, right_at, copy), assembly=True)

    assembly_plan = plan_assembly((left_group, group_at, right_group))
    (planned_copy,) = assembly_plan.copies
    assert planned_copy.target is copy
    assert planned_copy.owner is right_group
    plan = assembly_plan.placements
    assert [id(item.target) for item in plan] == [
        id(left),
        id(left_group),
        id(right),
        id(copy),
    ]
    assert [item.pose.position for item in plan] == [
        (-20, 0, 0),
        (100, 0, 0),
        (20, 0, 0),
        (20, 0, 0),
    ]
    assert plan[-1].action is None


def test_identity_copies_need_no_synthetic_native_placement():
    """Given: A component copied at identity and then explicitly positioned.
    When: Plan the resulting assembly placements.
    Then: Only the authored placement is scheduled, retaining its exact action.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    first = OccurrenceIR(part)
    second = OccurrenceIR(first)
    action = PlacementIR(second, "at", (25, 0, 0), (0, 0, 45))
    (planned,) = plan_assembly((part, first, second, action)).placements
    assert planned.action is action
    assert planned.target is second
    assert planned.pose.position == (25, 0, 0)
    assert planned.pose.rotation[0][0] == pytest.approx(2**-0.5)


def test_first_editable_placement_keeps_exact_parameter_expression():
    """Given: A linked occurrence with a first editable translation.
    When: Fold its initial pose for deferred placement.
    Then: Retain the original symbolic expression for native lowering.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    linked = OccurrenceIR(part)
    spacing = ParameterIR("spacing_mm", LiteralIR(30), "mm")
    action = PlacementIR(linked, "at", (spacing, 0, 0))
    (planned,) = plan_assembly((part, linked, action)).placements

    assert planned.action is action
    assert planned.action.xyz[0] is spacing
    assert planned.pose.position[0] is spacing
    assert planned.pose.position[1:] == (0, 0)
    assert planned.pose.matrix()[0][3] == 30


def test_fresh_instance_does_not_inherit_source_pose():
    """Given: A rotated and placed definition and two different link intents.
    When: Plan a fresh instance, a relative move and a normal copy.
    Then: The fresh instance starts at identity; the copy retains its source pose.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    at = PlacementIR(part, "at", (10, 20, 0), (0, 0, 90))
    fresh = OccurrenceIR(part, "Fresh", inherit_pose=False)
    move = PlacementIR(fresh, "move", (5, 0, 0))
    linked = OccurrenceIR(part, "Copy")
    plan = plan_assembly((part, at, fresh, move, linked))
    assert [item.target for item in plan.copies] == [fresh, linked]
    first, moved, inherited = plan.placements
    assert first.pose == Pose().apply(at)
    assert moved.pose == Pose(position=(5, 0, 0))
    assert inherited.pose == first.pose
    assert inherited.action is None
    assert fresh.to_dict(0) == {
        "type": "occurrence",
        "source": 0,
        "name": "Fresh",
        "inherit_pose": False,
    }
    assert linked.to_dict(0) == {
        "type": "occurrence",
        "source": 0,
        "name": "Copy",
    }


def test_fresh_instance_after_editable_source_has_independent_expression():
    """Given: An editable source pose followed by a fresh linked instance.
    When: Plan independent editable translations.
    Then: Retain both expressions and never add a synthetic inherited move.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    first_x = ParameterIR("first_x_mm", LiteralIR(30), "mm")
    fresh_x = ParameterIR("fresh_x_mm", LiteralIR(60), "mm")
    first = PlacementIR(part, "at", (first_x, 0, 0))
    fresh = OccurrenceIR(part, inherit_pose=False)
    second = PlacementIR(fresh, "at", (fresh_x, 0, 0))
    plan = plan_assembly((part, first, fresh, second))
    assert [item.action for item in plan.placements] == [first, second]
    assert plan.placements[0].pose.position[0] is first_x
    assert plan.placements[1].pose.position[0] is fresh_x
    assert [
        tuple(row[3] for row in item.pose.matrix()[:3]) for item in plan.placements
    ] == [(30, 0, 0), (60, 0, 0)]


def test_component_uses_original_ordered_occurrence_operations():
    """Given: A definition, placement, linked occurrence and repetition.
    When: Inspect the owner and produce its assembly plan.
    Then: Preserve the original actions, operands and exact local indices.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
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
    """Given: Equal but independent definitions and one named joint.
    When: Inspect its participants and build the assembly plan.
    Then: Retain exact endpoints, anchors and local indices.
    """
    parent = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
    child = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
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


def test_independent_occurrence_operation_is_not_silently_ignored_by_planning():
    """Given: A neutral occurrence operation without a planner mapping.
    When: Inspect a valid owner, reverse its chronology and plan it.
    Then: Retain valid neutral intent and explicitly reject unsupported lowering.
    """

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

    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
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


def test_assembly_planning_uses_the_same_authored_pose_state():
    """Given: Ordered placements, a linked copy and a fresh instance.
    When: Compare final neutral poses with the scheduled backend placements.
    Then: Keep exact copy-time, relative and symbolic placement semantics.
    """
    part = ComponentIR("Part", (Shape3DIR(BoxIR(10, 6, 4)),))
    at = PlacementIR(part, "at", (10, 20, 0), (0, 0, 90))
    linked = OccurrenceIR(part)
    move = PlacementIR(part, "move", (30, 0, 0))
    fresh = OccurrenceIR(part, inherit_pose=False)
    fresh_at = PlacementIR(fresh, "at", (60, 0, 0))
    objects = (part, at, linked, move, fresh, fresh_at)
    state = OwnerPoses.from_objects(objects)
    plan = plan_assembly(objects)
    last = {id(item.target): item.pose for item in plan.placements}
    for target in (part, linked, fresh):
        assert last[id(target)] == state.pose_of(target)
    assert state.pose_of(linked).position == (10, 20, 0)
    assert state.pose_of(part).position == (40, 20, 0)
