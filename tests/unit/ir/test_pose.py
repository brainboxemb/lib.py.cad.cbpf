"""Neutral pose preserves scalar identity until a numeric transform is needed."""

import pytest

from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.coordinates import project_xyz
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.pose import OwnerPoses, Pose
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import BinaryIR, LiteralIR, scalar_value
from cbpf.ir.shape import ShapeIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.rotation import rotation_matrix


def test_compose_keeps_symbolic_child_in_rotated_parent():
    """Given: A parent rotated 90 degrees and a symbolic child translation.
    When: Compose the two authored poses.
    Then: Preserve the parameter in parent Y and evaluate the exact matrix.
    """
    spacing = ParameterIR("spacing_mm", LiteralIR(12), "mm")
    parent = Pose((10, 20, 30), rotation_matrix((0, 0, 90)))
    result = parent.compose(Pose((spacing, 0, 0)))
    assert result.position[0] == 10
    assert result.position[2] == 30
    value = result.position[1]
    assert isinstance(value, BinaryIR)
    assert value.operator == "+"
    assert value.left == LiteralIR(20)
    assert value.right is spacing
    assert result.matrix() == (
        (0, -1, 0, 10),
        (1, 0, 0, 32),
        (0, 0, 1, 30),
        (0, 0, 0, 1),
    )


def test_ordered_move_and_rotate_retain_translation_expression():
    """Given: An authored symbolic placement and a later move and rotation.
    When: Fold the ordered actions into one pose.
    Then: Rotation preserves position and the move keeps the parameter identity.
    """
    part = ComponentIR("Part", (ShapeIR(BoxIR(10, 6, 4)),))
    spacing = ParameterIR("spacing_mm", LiteralIR(12), "mm")
    placed = Pose().apply(PlacementIR(part, "at", (spacing, 0, 0)))
    moved = placed.apply(PlacementIR(part, "move", (3, 0, 0)))
    rotated = moved.apply(PlacementIR(part, "rotate", (0, 0, 90)))
    assert rotated.position is moved.position
    value = rotated.position[0]
    assert isinstance(value, BinaryIR)
    assert value.left is spacing
    assert value.right == LiteralIR(3)
    assert rotated.matrix() == (
        (0, -1, 0, 15),
        (1, 0, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    )


def test_coefficient_policies_remain_distinct():
    """Given: A symbolic displacement with a very small literal coefficient.
    When: Apply occurrence snapping and literal shape projection.
    Then: Only the occurrence policy discards the near-zero contribution.
    """
    spacing = ParameterIR("spacing_mm", LiteralIR(12), "mm")
    point = (spacing, 0, 0)
    direction = (1e-13, 1, 0)
    assert project_xyz(point, direction) == 0
    exact = project_xyz(point, direction, snap=False)
    assert isinstance(exact, BinaryIR)
    assert exact.left is spacing
    assert exact.right == LiteralIR(1e-13)
    assert scalar_value(exact) == 12 * 1e-13


def test_owner_poses_preserve_copy_time_and_exact_occurrence_identity():
    """Given: Equal definitions, a symbolic placement and linked/fresh copies.
    When: Advance the same owner state before and after the source moves.
    Then: Preserve the original pose snapshot, parameter and exact identities.
    """
    part = ComponentIR("Part", (ShapeIR(BoxIR(10, 6, 4)),))
    other = ComponentIR("Part", (ShapeIR(BoxIR(10, 6, 4)),))
    spacing = ParameterIR("spacing_mm", LiteralIR(12), "mm")
    initial = PlacementIR(part, "at", (spacing, 0, 0))
    linked = OccurrenceIR(part)
    fresh = OccurrenceIR(part, inherit_pose=False)
    state = OwnerPoses.from_objects((part, other, initial, linked, fresh))
    copied = state.pose_of(linked)
    assert part == other and part is not other
    assert copied is state.pose_of(part)
    assert copied.position[0] is spacing
    assert state.pose_of(other) == state.pose_of(fresh) == Pose()

    state.advance(PlacementIR(part, "move", (3, 0, 0)))
    assert scalar_value(state.pose_of(part).position[0]) == 15
    assert state.pose_of(linked) is copied
    assert state.pose_of(linked).position[0] is spacing


@pytest.mark.parametrize("linked", [True, False])
def test_owner_poses_reject_foreign_occurrence_before_use(linked):
    """Given: An action referencing a foreign but equal definition.
    When: Fold a local owner prefix.
    Then: Reject missing exact source membership with the established diagnostic.
    """
    part = ComponentIR("Part", (ShapeIR(BoxIR(10, 6, 4)),))
    foreign = ComponentIR("Part", (ShapeIR(BoxIR(10, 6, 4)),))
    action = (
        OccurrenceIR(foreign)
        if linked
        else PlacementIR(foreign, "at", (10, 0, 0))
    )
    message = (
        "Linked datum occurrence must retain its source."
        if linked
        else "Missing earlier occurrence placement."
    )
    with pytest.raises(ForgeError, match=message) as caught:
        OwnerPoses.from_objects((part, action))
    assert caught.value.code == "INVALID_OCCURRENCE_DATUM"
