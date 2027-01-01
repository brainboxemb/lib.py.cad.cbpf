"""Semantic source policy for applied operation repetition."""

import math

from cbpf.ir.operations.history import (
    Continuity,
    Relation,
    is_applied_repeat,
    lineage_of,
    receiver_history,
)
from cbpf.ir.shape import BodyPatternIR, FeatureMirrorIR, Shape3DIR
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


def selected_relation(node: Shape3DIR) -> Relation | None:
    """Identify an authored relation on the same material receiver."""
    link = lineage_of(node)
    if link is None or link.continuity is not Continuity.SAME:
        return None
    return link.relation


def material_history_contains(receiver: Shape3DIR, selected: Shape3DIR) -> bool:
    """Follow an uninterrupted material application history to an exact source."""
    for node in receiver_history(receiver):
        if selected_relation(node) not in (Relation.JOIN, Relation.CUT):
            return False
        if node is selected:
            return True
    return False


def allows_repeat_selection(
    repeat: BodyPatternIR | FeatureMirrorIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Check history and repeat intent, never the material tool's geometry."""
    receiver = repeat.source
    if isinstance(repeat, BodyPatternIR):
        if len(sources) == 1:
            selected = sources[0]
            relation = selected_relation(selected)
            return (
                is_applied_repeat(selected)
                or material_history_contains(receiver, selected)
                or (relation is Relation.MODIFIER and selected is receiver)
            )
        return all(
            selected_relation(node) is not Relation.JOIN
            or (
                repeat.kind == "rectangular"
                and (
                    node is receiver or _dependent_join_suffix(receiver, node, sources)
                )
            )
            for node in sources
        )
    if is_complete_join_cut_mirror(repeat, sources):
        return True
    return all(
        selected_relation(node) in (Relation.CUT, Relation.MODIFIER)
        or is_applied_repeat(node)
        or (
            selected_relation(node) is Relation.JOIN
            and (
                (len(sources) == 1 and node is receiver)
                or _dependent_join_suffix(receiver, node, sources)
            )
        )
        for node in sources
    )


def is_consuming_join_row(pattern: BodyPatternIR) -> bool:
    """Allow a consuming join only for the existing immediate default row."""
    sources = pattern.feature_sources()
    return (
        len(sources) == 1
        and sources[0] is pattern.source
        and selected_relation(pattern.source) is Relation.JOIN
        and _default_linear_row(pattern)
    )


def is_consuming_cut_row_mirror(
    mirror: FeatureMirrorIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Recognize the exact cut and its own immediate row, not its tool type."""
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
        or selected_relation(cut) is not Relation.CUT
    ):
        return False
    selected = pattern.feature_sources()
    return len(selected) == 1 and selected[0] is cut


def is_complete_join_cut_mirror(
    mirror: FeatureMirrorIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Recognize a consecutive group of joins followed by cuts across YZ."""
    if mirror.plane is not Plane.YZ or len(sources) < 2:
        return False
    suffix = tuple(receiver_history(mirror.source))[: len(sources)]
    if tuple(map(id, reversed(suffix))) != tuple(map(id, sources)):
        return False
    relations = tuple(selected_relation(node) for node in sources)
    joins = relations.count(Relation.JOIN)
    cuts = relations.count(Relation.CUT)
    return (
        joins > 0
        and cuts > 0
        and relations == (Relation.JOIN,) * joins + (Relation.CUT,) * cuts
    )


def _default_linear_row(pattern: BodyPatternIR) -> bool:
    return (
        pattern.kind == "linear"
        and pattern.alignment == ("start",)
        and pattern.reversed == (False,)
        and not pattern.suppress
    )


def _dependent_join_suffix(
    receiver: Shape3DIR, selected: Shape3DIR, sources: tuple[Shape3DIR, ...]
) -> bool:
    """Require the selected join and its complete downstream cut/modifier chain."""
    members = {id(node) for node in sources}
    has_cut = False
    for node in receiver_history(receiver):
        if id(node) not in members:
            return False
        if node is selected:
            return has_cut
        relation = selected_relation(node)
        if relation is Relation.CUT:
            has_cut = True
        elif relation is not Relation.MODIFIER:
            return False
    return False
