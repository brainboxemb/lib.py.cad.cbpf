"""Eligibility policy for exact applied feature patterns."""

import math

from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import receiver_history
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.primitives3d.hole import HoleIR
from cbpf.ir.shape import (
    BodyPatternIR,
    BooleanIR,
    DraftIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    Shape3DIR,
    Translation3DIR,
)
from cbpf.ir.sketch import SketchIR
from cbpf.shared.geometry import Plane


def is_empty_applied_repeat(node: Shape3DIR) -> bool:
    """Determine initially empty generated membership from authored quantities."""
    geometry = node.geometry
    if isinstance(geometry, BodyPatternIR) and geometry.has_feature_source:
        count = math.prod(geometry.initial_counts)
        return count == 1 + len(geometry.suppress) or all(
            is_empty_applied_repeat(source) for source in geometry.feature_sources()
        )
    if isinstance(geometry, FeatureMirrorIR):
        return all(
            is_empty_applied_repeat(source) for source in geometry.feature_sources()
        )
    return False


def is_cut_or_revolve_pattern(pattern: BodyPatternIR) -> bool:
    """Recognize the existing singular cut or direct revolve replay scope.

    This checks adapter capability, not a separate source index.
    Intervening rigid transforms and other feature families are outside
    the existing singular cut/revolve replay coverage.
    """
    sources = pattern.feature_sources()
    if len(sources) != 1:
        return False
    selected = sources[0]
    for node in receiver_history(pattern.source):
        geometry = node.geometry
        if node is selected:
            return isinstance(geometry, HoleIR) or (
                isinstance(geometry, BooleanIR)
                and (geometry.operation == "cut" or geometry.is_direct_revolve_join())
            )
        if not isinstance(geometry, (BooleanIR, HoleIR)):
            return False
    return False


def is_immediate_feature_pattern(pattern: BodyPatternIR) -> bool:
    """Identify an immediate modifier or additive application."""
    sources = pattern.feature_sources()
    return (
        len(sources) == 1
        and sources[0] is pattern.source
        and (
            isinstance(pattern.source.geometry, EdgeModifierIR)
            or is_immediate_additive_pattern(pattern)
        )
    )


def is_immediate_additive_pattern(pattern: BodyPatternIR) -> bool:
    """Identify a singular immediate authored join."""
    sources = pattern.feature_sources()
    applied = pattern.source.geometry
    return (
        len(sources) == 1
        and sources[0] is pattern.source
        and isinstance(applied, BooleanIR)
        and applied.operation == "join"
    )


def is_eligible_additive_source(pattern: BodyPatternIR, selected: Shape3DIR) -> bool:
    """Apply the existing additive restriction to each selected source."""
    applied = selected.geometry
    if (
        pattern.kind != "rectangular"
        or selected is not pattern.source
        or not isinstance(applied, BooleanIR)
        or applied.operation != "join"
    ):
        return False
    if symbolic_cylinder_join_chain(pattern) is not None:
        return True
    tool = applied.right.geometry
    if isinstance(applied.right.literal_primitive_geometry(), CylinderIR):
        return True
    if (
        isinstance(tool, ExtrudeIR)
        and not tool.through_all
        and not tool.has_extended_extent
        and isinstance(tool.source, SketchIR)
        and isinstance(tool.source.plane, Face)
        and tool.source.plane.owner is applied.left
    ):
        return True
    return False


def symbolic_cylinder_join_chain(
    pattern: BodyPatternIR,
) -> tuple[Shape3DIR, ...] | None:
    """Recognize only an immediate singular repeat of a relative cylinder move."""
    if (
        len(pattern.operation_refs or ()) != 1
        or pattern.feature_source() is not pattern.source
        or pattern.kind != "rectangular"
        or pattern.direction != (1, 0, 0)
        or pattern.direction2 != (0, 1, 0)
        or pattern.alignment != ("start", "start")
        or pattern.reversed != (False, False)
        or pattern.suppress
    ):
        return None
    applied = pattern.source.geometry
    if not isinstance(applied, BooleanIR) or applied.operation != "join":
        return None
    return moved_cylinder_chain(applied.right)


def moved_cylinder_chain(node: Shape3DIR) -> tuple[Shape3DIR, ...] | None:
    """Recognize an unannotated relative move chain ending in a cylinder."""
    if not isinstance(node.geometry, Translation3DIR):
        return None
    chain = []
    for snapshot in node.operations.snapshots():
        if (
            snapshot.name is not None
            or snapshot.feature_name is not None
            or snapshot.operation_name is not None
            or snapshot.material is not None
            or snapshot.appearance is not None
        ):
            return None
        chain.append(snapshot)
        if isinstance(snapshot.geometry, Translation3DIR):
            continue
        if isinstance(snapshot.geometry, CylinderIR):
            return tuple(chain)
        return None
    return None


def is_consuming_join_row(pattern: BodyPatternIR) -> bool:
    """Allow a consuming join only for the existing default row."""
    return is_immediate_additive_pattern(pattern) and _default_linear_row(pattern)


def is_drafted_cut_row_mirror(
    mirror: FeatureMirrorIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Admit exactly the consuming cut and its own immediate linear row."""
    if len(sources) != 2 or mirror.plane is not Plane.YZ:
        return False
    cut, repeated = sources
    pattern = repeated.geometry
    if (
        repeated is not mirror.source
        or not isinstance(pattern, BodyPatternIR)
        or pattern.source is not cut
        or not pattern.has_feature_source
        or not _default_linear_row(pattern)
        or not _drafted_application(cut, "cut")
    ):
        return False
    selected = pattern.feature_sources()
    return len(selected) == 1 and selected[0] is cut


def is_eligible_additive_group(
    receiver: Shape3DIR, selected: Shape3DIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Admit a cylinder join followed by its explicitly selected cut group."""
    geometry = selected.geometry
    if (
        not isinstance(geometry, BooleanIR)
        or geometry.operation != "join"
        or not isinstance(geometry.right.literal_primitive_geometry(), CylinderIR)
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


def _default_linear_row(pattern: BodyPatternIR) -> bool:
    return (
        pattern.kind == "linear"
        and pattern.alignment == ("start",)
        and pattern.reversed == (False,)
        and not pattern.suppress
    )


def _drafted_application(node: Shape3DIR, operation: str) -> bool:
    geometry = node.geometry
    if not isinstance(geometry, BooleanIR) or geometry.operation != operation:
        return False
    tool = geometry.right.geometry
    return isinstance(tool, DraftIR) and (
        isinstance(tool.source.geometry, BoxIR)
        or (
            isinstance(tool.source.geometry, ExtrudeIR)
            and any(isinstance(face, str) for face in tool.faces)
        )
    )
