"""Resolve the bounded authored contour provenance of an extrusion."""

from forge.ir.extrude import ExtrudeIR
from forge.ir.shape import (
    BodyCopyIR,
    BodyMirrorIR,
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    EdgeModifierIR,
    HoleIR,
    ShapeIR,
)
from forge.ir.sketch import ContourIR, ProfileMoveIR, SketchIR


def contours(shape: ShapeIR) -> tuple[ContourIR, ...]:
    """Read authored material contours through wrappers and cuts."""
    geometry = shape.geometry
    while True:
        if isinstance(geometry, BooleanIR) and geometry.operation == "cut":
            geometry = geometry.left.geometry
        elif isinstance(
            geometry,
            (
                BodyCopyIR,
                BodyMirrorIR,
                BodyMoveIR,
                BodyRenameIR,
                BodyRotateIR,
                EdgeModifierIR,
                HoleIR,
            ),
        ):
            geometry = geometry.source.geometry
        else:
            break
    if not isinstance(geometry, ExtrudeIR):
        return ()
    source = geometry.source
    if isinstance(source, SketchIR):
        return tuple(c for c in source.entities if isinstance(c, ContourIR))
    while isinstance(source, ProfileMoveIR):
        source = source.source
    return (source,) if isinstance(source, ContourIR) else ()
