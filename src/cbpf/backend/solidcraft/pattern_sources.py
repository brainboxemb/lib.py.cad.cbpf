"""Eligibility policy for exact applied feature patterns."""

import math

from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import receiver_history
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.primitives3d.hole import HoleIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import (
    BodyPatternIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    ShapeIR,
)
from cbpf.ir.sketch import ContourIR, SketchIR
from cbpf.shared.geometry.plane import Plane


def is_empty_applied_repeat(node: ShapeIR) -> bool:
    """Determine initially empty generated membership from authored quantities."""
    geometry = node.geometry
    if isinstance(geometry, BodyPatternIR) and geometry.has_feature_source:
        count = math.prod(int(scalar_value(value)) for value in geometry.counts)
        return count == 1 + len(geometry.suppress) or all(
            is_empty_applied_repeat(source) for source in geometry.feature_sources()
        )
    if isinstance(geometry, FeatureMirrorIR):
        return all(
            is_empty_applied_repeat(source) for source in geometry.feature_sources()
        )
    return False


def is_immediate_feature_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the supported exact immediate operation-reference subset."""
    return pattern.feature_source() is pattern.source and (
        isinstance(pattern.source.geometry, EdgeModifierIR)
        or is_immediate_additive_pattern(pattern)
    )


def is_immediate_additive_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the admitted immediate additive feature subset."""
    return is_eligible_additive_source(pattern, pattern.feature_source())


def is_eligible_additive_source(pattern: BodyPatternIR, selected: ShapeIR) -> bool:
    """Apply the existing additive restriction to each selected source."""
    applied = selected.geometry
    if (
        selected is not pattern.source
        or not isinstance(applied, BooleanIR)
        or applied.operation != "join"
    ):
        return False
    if pattern.kind == "linear":
        return is_detached_tapered_contour(applied.right)
    if pattern.kind != "rectangular":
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


def is_detached_tapered_contour(tool: ShapeIR) -> bool:
    """Identify the bounded direct drafted contour operand for a feature pattern."""
    geometry = tool.geometry
    return (
        isinstance(geometry, ExtrudeIR)
        and geometry.taper_deg != 0
        and isinstance(geometry.source, SketchIR)
        and isinstance(geometry.source.plane, Plane)
        and len(geometry.source.entities) == 1
        and isinstance(geometry.source.entities[0], ContourIR)
        and tool.position == (0, 0, 0)
        and tool.name is None
        and tool.feature_name is None
        and tool.operation_name is None
        and tool.material is None
        and tool.appearance is None
    )


def is_eligible_additive_group(
    receiver: ShapeIR, selected: ShapeIR, sources: tuple[ShapeIR, ...]
) -> bool:
    """Admit a cylinder join followed by its explicitly selected cut group."""
    geometry = selected.geometry
    if (
        not isinstance(geometry, BooleanIR)
        or geometry.operation != "join"
        or not isinstance(geometry.right.geometry, CylinderIR)
    ):
        return False
    members = {id(node) for node in sources}
    has_cut = False
    for node in receiver_history(receiver):
        if id(node) not in members:
            return False
        if node is selected:
            return has_cut
        applied = node.geometry
        if isinstance(applied, HoleIR) or (
            isinstance(applied, BooleanIR) and applied.operation == "cut"
        ):
            has_cut = True
        elif not isinstance(applied, EdgeModifierIR):
            return False
    return False
