"""Resolve the bounded authored contour provenance of an extrusion."""

from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import Relation, lineage_of
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.shape import BodyPatternIR, EdgeModifierIR, ShapeIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetEdgeFlangeIR, SheetFoldIR, SheetHemIR
from cbpf.ir.sketch import ContourIR, ProfileMoveIR, SketchIR


def contours(shape: ShapeIR) -> tuple[ContourIR, ...]:
    """Read authored material contours through wrappers and cuts."""
    current = shape
    crossed_pattern = False
    while True:
        lineage = lineage_of(current)
        if lineage is None:
            break
        # Authored contour provenance may cross copies/reflections, but not
        # shell, pattern, join or intersection operations.
        if (
            isinstance(current.geometry, BodyPatternIR)
            and current.geometry.has_feature_source
        ):
            crossed_pattern = True
            current = lineage.receiver
        elif lineage.relation in (
            Relation.CUT,
            Relation.COPY,
            Relation.MIRROR,
            Relation.TRANSFORM,
        ) or isinstance(
            current.geometry,
            (EdgeModifierIR, SheetEdgeFlangeIR, SheetFoldIR, SheetHemIR),
        ):
            current = lineage.receiver
        else:
            break
    geometry = current.geometry
    if isinstance(geometry, RevolveIR):
        return tuple(c for c in geometry.source.entities if isinstance(c, ContourIR))
    if crossed_pattern:
        return ()
    if isinstance(geometry, SheetBaseIR):
        return tuple(c for c in geometry.blank.entities if isinstance(c, ContourIR))
    if not isinstance(geometry, ExtrudeIR):
        return ()
    source = geometry.source
    if isinstance(source, SketchIR):
        return tuple(c for c in source.entities if isinstance(c, ContourIR))
    while isinstance(source, ProfileMoveIR):
        source = source.source
    return (source,) if isinstance(source, ContourIR) else ()
