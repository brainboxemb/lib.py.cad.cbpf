"""Direct neutral assembly snapshots must agree with authored datum intent."""

from dataclasses import replace

import pytest

from cbpf.ir.assembly_placement import resolve_relative
from cbpf.ir.component import (
    ComponentIR,
    OccurrenceDatum,
    OccurrenceIR,
    PlacementIR,
    RelativePlacementIR,
    validate_owner,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.shape import Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor import Anchor


def test_relative_snapshot_uses_validated_copy_time_history():
    """Given: A moved support copied before a later source move.
    When: Validate a relative alignment using the copy as its support.
    Then: The captured support height, not the later source height, is used.
    """
    base_shape = Shape3DIR(BoxIR(10, 10, 10))
    child_shape = Shape3DIR(BoxIR(4, 4, 6))
    base = ComponentIR("Base", (base_shape,))
    child = ComponentIR("Child", (child_shape,))
    copy = OccurrenceIR(base)
    prefix = (
        base,
        PlacementIR(base, "at", (0, 0, 20)),
        copy,
        PlacementIR(base, "move", (0, 0, 50)),
        child,
    )
    relative = RelativePlacementIR(
        "align",
        OccurrenceDatum((copy,), base_shape, Anchor.TOP),
        OccurrenceDatum((child,), child_shape, Anchor.BOTTOM),
    )
    action = resolve_relative(relative, prefix)
    assert action.xyz == (0, 0, 28)
    validate_owner((*prefix, action))
    with pytest.raises(ForgeError, match="inconsistent coordinates") as error:
        validate_owner((*prefix, replace(action, xyz=(0, 0, 78))))
    assert error.value.code == "INVALID_OCCURRENCE_DATUM"


def test_relative_snapshot_rejects_equal_named_distinct_parameter():
    """Given: Two identical declarations with distinct object identities.
    When: Substitute the second declaration into a resolved relative placement.
    Then: Equal initial coordinates do not establish authored identity.
    """
    first = ParameterIR("offset_mm", LiteralIR(12), "mm")
    second = ParameterIR("offset_mm", LiteralIR(12), "mm")
    base_shape = Shape3DIR(BoxIR(10, 10, 10))
    child_shape = Shape3DIR(BoxIR(4, 4, 6))
    base = ComponentIR("Base", (base_shape,))
    child = ComponentIR("Child", (child_shape,))
    prefix = (base, child)
    relative = RelativePlacementIR(
        "on",
        OccurrenceDatum((base,), base_shape, Anchor.TOP),
        OccurrenceDatum((child,), child_shape, Anchor.BOTTOM),
        (first, 0),
    )
    action = resolve_relative(relative, prefix)
    assert action.xyz[0] is first
    assert tuple(map(scalar_value, action.xyz)) == (12, 0, 8)
    validate_owner((*prefix, action))
    with pytest.raises(ForgeError, match="inconsistent coordinates"):
        validate_owner((*prefix, replace(action, xyz=(second, 0, 8))))


def test_relative_snapshot_rejects_forged_orientation():
    """Given: A surface-mated child on the support's right side.
    When: Replace its derived orientation with an identity rotation.
    Then: The same translation is insufficient to validate the mating.
    """
    base_shape = Shape3DIR(BoxIR(10, 10, 10))
    child_shape = Shape3DIR(BoxIR(4, 4, 6))
    base = ComponentIR("Base", (base_shape,))
    child = ComponentIR("Child", (child_shape,))
    prefix = (base, child)
    relative = RelativePlacementIR(
        "on",
        OccurrenceDatum((base,), base_shape, Anchor.RIGHT),
        OccurrenceDatum((child,), child_shape, Anchor.BOTTOM),
    )
    action = resolve_relative(relative, prefix)
    validate_owner((*prefix, action))
    with pytest.raises(ForgeError, match="inconsistent rotation"):
        validate_owner((*prefix, replace(action, rotation=(0, 0, 0))))
    with pytest.raises(ForgeError, match="earlier root"):
        validate_owner((child, action))
