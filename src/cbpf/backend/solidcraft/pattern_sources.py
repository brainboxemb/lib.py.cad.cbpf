"""Eligibility policy for exact applied feature patterns."""

from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, EdgeModifierIR, Face, ShapeIR
from cbpf.ir.sketch import SketchIR


def is_immediate_feature_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the supported exact immediate operation-reference subset."""
    return pattern.feature_source() is pattern.source and (
        isinstance(pattern.source.geometry, EdgeModifierIR)
        or is_immediate_additive_pattern(pattern)
    )


def is_immediate_additive_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the qualified immediate rectangular additive native seed subset."""
    return is_eligible_additive_source(pattern, pattern.feature_source())


def is_eligible_additive_source(pattern: BodyPatternIR, selected: ShapeIR) -> bool:
    """Apply the existing additive restriction to each selected source."""
    applied = selected.geometry
    if (
        pattern.kind != "rectangular"
        or selected is not pattern.source
        or not isinstance(applied, BooleanIR)
        or applied.operation != "join"
    ):
        return False
    tool = applied.right.geometry
    if isinstance(tool, CylinderIR):
        return True
    if (
        isinstance(tool, ExtrudeIR)
        and not tool.through_all
        and isinstance(tool.source, SketchIR)
        and isinstance(tool.source.plane, Face)
        and tool.source.plane.owner is applied.left
    ):
        return True
    return False
