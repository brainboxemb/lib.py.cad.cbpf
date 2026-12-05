"""Preserve the exact typed plan boundary during native lowering extraction."""

from forge.backend.solidcraft.translators import plan, shape


def test_moved_plan_values_preserve_class_identity():
    """Given: Existing imports of the planner's three immutable DTOs.
    When: The values move to their cohesive plan owner.
    Then: Old and new import paths refer to the identical classes.
    """
    assert shape.AttachmentPlan is plan.AttachmentPlan
    assert shape.JoinEdgePlan is plan.JoinEdgePlan
    assert shape.PlannedCommand is plan.PlannedCommand
