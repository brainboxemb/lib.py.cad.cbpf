"""Shared eligibility policy for exact applied additive native pattern sources."""

from forge.ir.extrude import ExtrudeIR
from forge.ir.primitives3d import CylinderIR
from forge.ir.shape import BodyPatternIR, BooleanIR, Face
from forge.ir.sketch import SketchIR


def is_immediate_additive_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the qualified immediate rectangular additive native seed subset."""
    selected = pattern.feature_source()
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

