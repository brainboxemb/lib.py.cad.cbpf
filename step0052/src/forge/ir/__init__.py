"""Backend-independent model intent."""

from forge.ir.box import BoxIR
from forge.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from forge.ir.cone import ConeIR
from forge.ir.cylinder import CylinderIR
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyMoveIR,
    BodyPatternIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    EdgeModifierIR,
    HoleIR,
    ShapeIR,
)
from forge.ir.sketch import (
    ArcThroughSegmentIR,
    Circle2DIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
    Rectangle2DIR,
    SketchIR,
)
from forge.ir.sphere import SphereIR
from forge.ir.torus import TorusIR

__all__ = [
    "AlignmentIR",
    "ArcThroughSegmentIR",
    "AttachmentIR",
    "BodyCopyIR",
    "BodyMirrorIR",
    "BodyMoveIR",
    "BodyPatternIR",
    "BodyRenameIR",
    "BodyRotateIR",
    "BooleanIR",
    "EdgeModifierIR",
    "HoleIR",
    "BoxIR",
    "Circle2DIR",
    "ComponentIR",
    "ContourIR",
    "ContourVertexIR",
    "ConeIR",
    "CylinderIR",
    "ExtrudeIR",
    "LineSegmentIR",
    "ModelIR",
    "OccurrenceIR",
    "PlacementIR",
    "Rectangle2DIR",
    "ShapeIR",
    "SketchIR",
    "SphereIR",
    "TorusIR",
]
