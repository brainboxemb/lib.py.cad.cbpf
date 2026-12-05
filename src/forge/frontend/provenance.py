"""Resolve the bounded authored contour provenance of an extrusion."""

from forge.ir.extrude import ExtrudeIR
from forge.ir.operations.history import Relation, lineage_of
from forge.ir.shape import EdgeModifierIR, ShapeIR
from forge.ir.sketch import ContourIR, ProfileMoveIR, SketchIR


def contours(shape: ShapeIR) -> tuple[ContourIR, ...]:
    """Read authored material contours through wrappers and cuts."""
    current = shape
    while True:
        lineage = lineage_of(current)
        if lineage is None:
            break
        # Authored contour provenance may cross copies/reflections, but not
        # shell, pattern, join or intersection operations.
        if lineage.relation in (
            Relation.CUT,
            Relation.COPY,
            Relation.MIRROR,
            Relation.TRANSFORM,
        ) or isinstance(current.geometry, EdgeModifierIR):
            current = lineage.receiver
        else:
            break
    geometry = current.geometry
    if not isinstance(geometry, ExtrudeIR):
        return ()
    source = geometry.source
    if isinstance(source, SketchIR):
        return tuple(c for c in source.entities if isinstance(c, ContourIR))
    while isinstance(source, ProfileMoveIR):
        source = source.source
    return (source,) if isinstance(source, ContourIR) else ()
