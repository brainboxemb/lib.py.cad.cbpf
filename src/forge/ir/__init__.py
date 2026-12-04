"""Backend-independent model intent."""

from forge.ir.box import BoxIR
from forge.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from forge.ir.cylinder import CylinderIR
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    ShapeIR,
)
from forge.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from forge.ir.sphere import SphereIR

__all__ = [
    "AlignmentIR",
    "AttachmentIR",
    "BodyCopyIR",
    "BodyMirrorIR",
    "BodyMoveIR",
    "BodyRenameIR",
    "BodyRotateIR",
    "BooleanIR",
    "BoxIR",
    "Circle2DIR",
    "ComponentIR",
    "CylinderIR",
    "ExtrudeIR",
    "ModelIR",
    "OccurrenceIR",
    "PlacementIR",
    "Rectangle2DIR",
    "ShapeIR",
    "SketchIR",
    "SphereIR",
]
