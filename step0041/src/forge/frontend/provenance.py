"""Resolve the bounded authored contour provenance of an extrusion."""

from forge.ir.extrude import ExtrudeIR
from forge.ir.shape import (
    BodyCopyIR,
    BodyMirrorIR,
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    EdgeModifierIR,
    ShapeIR,
)
from forge.ir.sketch import ContourIR, ProfileMoveIR, SketchIR


def contours(shape: ShapeIR) -> tuple[ContourIR, ...]:
    """Read direct extrusion contours through single-source wrappers."""
    geometry = shape.geometry
    while isinstance(
        geometry,
        (
            BodyCopyIR,
            BodyMirrorIR,
            BodyMoveIR,
            BodyRenameIR,
            BodyRotateIR,
            EdgeModifierIR,
        ),
    ):
        geometry = geometry.source.geometry
    if not isinstance(geometry, ExtrudeIR):
        return ()
    source = geometry.source
    if isinstance(source, SketchIR):
        return tuple(c for c in source.entities if isinstance(c, ContourIR))
    while isinstance(source, ProfileMoveIR):
        source = source.source
    return (source,) if isinstance(source, ContourIR) else ()
