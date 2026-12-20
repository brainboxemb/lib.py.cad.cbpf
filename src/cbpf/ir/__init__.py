"""Backend-independent model intent."""

from cbpf.ir.component import (
    ComponentIR,
    OccurrenceIR,
    OccurrencePatternIR,
    PlacementIR,
)
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.geometry import Shape2DIR, ShapeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.model import ModelIR
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR, TorusIR
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyPatternIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    DraftIR,
    EdgeModifierIR,
    FeatureMirrorIR,
    HoleIR,
    Move3DIR,
    Position3DIR,
    ScaleIR,
    Shape3DIR,
    ShellIR,
    SplitIR,
)
from cbpf.ir.sketch import (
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
    "Move3DIR",
    "Position3DIR",
    "BodyPatternIR",
    "BodyRenameIR",
    "BodyRotateIR",
    "BooleanIR",
    "DraftIR",
    "EdgeModifierIR",
    "FeatureMirrorIR",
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
    "OccurrencePatternIR",
    "PlacementIR",
    "Rectangle2DIR",
    "RevolveIR",
    "ShapeIR",
    "Shape2DIR",
    "Shape3DIR",
    "ShellIR",
    "ScaleIR",
    "SplitIR",
    "SketchIR",
    "SphereIR",
    "TorusIR",
]
