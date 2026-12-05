"""Preserve the exact typed plan boundary during native lowering extraction."""

import pytest

from forge.backend.solidcraft.commands import BoxCommand, MoveCommand
from forge.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from forge.backend.solidcraft.commands.naming import RenameBodyCommand
from forge.backend.solidcraft.translators import plan, shape
from forge.ir.primitives3d import BoxIR
from forge.ir.shape import BodyMirrorIR, BodyMoveIR, ShapeIR
from forge.shared.geometry import Plane


def test_moved_plan_values_preserve_class_identity():
    """Given: Existing imports of the planner's three immutable DTOs.
    When: The values move to their cohesive plan owner.
    Then: Old and new import paths refer to the identical classes.
    """
    assert shape.AttachmentPlan is plan.AttachmentPlan
    assert shape.JoinEdgePlan is plan.JoinEdgePlan
    assert shape.PlannedCommand is plan.PlannedCommand


@pytest.mark.verifies("VER-BMIRROR-EXACT-PLAN", id="TEST-BMIRROR-EXACT-PLAN")
def test_named_mirror_plan_preserves_exact_source_and_survivor():
    """Given: A named moved box and its named reflected result.
    When: Plan the native reflection followed by a relative move.
    Then: Preserve the historical rename, adjacent removal and survivor index.
    """
    source = ShapeIR(BoxIR(10, 6, 4), name="Part")
    mirrored = ShapeIR(BodyMirrorIR(source, Plane.YZ), name="Part")
    moved = ShapeIR(BodyMoveIR(mirrored, (20, 0, 0)))
    actual = shape.ShapeTranslator().translate_shape(moved)
    expected = [
        plan.PlannedCommand(
            BoxCommand(10, 6, 4, (-5, -3, -2), "Part"), expected_name="Part"
        ),
        plan.PlannedCommand(RenameBodyCommand("__forge_mirror_1_Part"), 0),
        plan.PlannedCommand(
            MirrorCommand(Plane.YZ, result_name="Part"), 1, expected_name="Part"
        ),
        plan.PlannedCommand(RemoveCommand(), 1),
        plan.PlannedCommand(MoveCommand((20, 0, 0), None), 2),
    ]
    assert actual == expected
