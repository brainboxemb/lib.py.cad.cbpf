"""Backend-independent model intent."""

from forge.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from forge.ir.extrude import ExtrudeIR
from forge.ir.loft import LoftIR
from forge.ir.model import ModelIR
from forge.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR, TorusIR
from forge.ir.revolve import AxisLineIR, RevolveIR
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
    ShellIR,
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

__all__ = [
    "AlignmentIR",
    "AxisLineIR",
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
    "LoftIR",
    "ModelIR",
    "OccurrenceIR",
    "PlacementIR",
    "Rectangle2DIR",
    "RevolveIR",
    "ShapeIR",
    "ShellIR",
    "SketchIR",
    "SphereIR",
    "TorusIR",
]
