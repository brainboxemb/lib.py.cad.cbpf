"""Backend-independent Python CAD interface."""

from cbpf.frontend import (
    ArcBy,
    ArcTo,
    Assembly,
    Box,
    Circle2D,
    Close,
    Component,
    Cone,
    Cylinder,
    Down,
    Ellipse2D,
    Left,
    LineBy,
    LineTo,
    OpenSketchChain,
    OvalTube,
    Path2D,
    Polygon2D,
    Rectangle2D,
    RectTube,
    RegularPolygon2D,
    Right,
    RoundedRectangle2D,
    Sketch,
    SketchChain,
    SketchPattern,
    SketchProfileSelection,
    SlotArcCenter2D,
    SlotArcThreePoint2D,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
    Sphere,
    Start,
    TaperedBox,
    Text2D,
    Torus,
    Tube,
    Up,
)
from cbpf.frontend.axis_line import AxisLine
from cbpf.frontend.shapes.shape3d import cut
from cbpf.frontend.components.component import (
    ChildReference,
    Occurrence,
    OccurrencePattern,
    assembly,
    component,
)
from cbpf.frontend.components.properties import ComponentProperties
from cbpf.frontend.features.feature import Feature, feature
from cbpf.frontend.operations.extrusion import ToObject
from cbpf.frontend.operations.loft import Loft
from cbpf.frontend.parameters import Parameter, cadmath, half, midpoint, num
from cbpf.frontend.parameters.compensation import Compensation, grow, shrink
from cbpf.frontend.presentation import Material
from cbpf.frontend.primitives3d import (
    CounterboreHole,
    CountersinkHole,
    Hole,
    PlacedHole,
    ThreadedHole,
)
from cbpf.frontend.primitives3d.plastic import (
    Boss,
    Lip,
    PlacedPlasticFeature,
    PlasticFeature,
    Rest,
    SnapFit,
)
from cbpf.ir.component import OccurrenceDatum
from cbpf.ir.drawing import DrawingDimension, DrawingNote, DrawingRevision, DrawingView
from cbpf.ir.shape import Face, Reference
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import (
    Anchor,
    Axis,
    Direction,
    Edges,
    Faces,
    Keep,
    Plane,
    Vector,
)
from cbpf.shared.geometry.anchor_frame import AnchorFrame
from cbpf.shared.geometry.plane import ConstructionPlane
from cbpf.shared.geometry.scale_pivot import ScalePivot

# Cardinal selectors share the existing Anchor composition vocabulary.
TOP: Anchor = Anchor.TOP
"""Alias for Anchor.TOP."""

BOTTOM: Anchor = Anchor.BOTTOM
"""Alias for Anchor.BOTTOM."""

LEFT: Anchor = Anchor.LEFT
"""Alias for Anchor.LEFT."""

RIGHT: Anchor = Anchor.RIGHT
"""Alias for Anchor.RIGHT."""

FRONT: Anchor = Anchor.FRONT
"""Alias for Anchor.FRONT."""

BACK: Anchor = Anchor.BACK
"""Alias for Anchor.BACK."""

__all__ = [
    "TOP",
    "BOTTOM",
    "LEFT",
    "RIGHT",
    "FRONT",
    "BACK",
    "ArcBy",
    "ArcTo",
    "Close",
    "Down",
    "Left",
    "Loft",
    "LineBy",
    "LineTo",
    "Path2D",
    "Right",
    "Start",
    "Up",
    "Anchor",
    "AnchorFrame",
    "Assembly",
    "Axis",
    "AxisLine",
    "Box",
    "ChildReference",
    "Circle2D",
    "Component",
    "ComponentProperties",
    "Compensation",
    "Cone",
    "ConstructionPlane",
    "Cylinder",
    "Direction",
    "DrawingDimension",
    "DrawingNote",
    "DrawingRevision",
    "DrawingView",
    "Hole",
    "Boss",
    "Lip",
    "Rest",
    "SnapFit",
    "PlasticFeature",
    "PlacedPlasticFeature",
    "PlacedHole",
    "CounterboreHole",
    "CountersinkHole",
    "ThreadedHole",
    "Face",
    "Edges",
    "Faces",
    "Keep",
    "ForgeError",
    "Feature",
    "Material",
    "Parameter",
    "Occurrence",
    "OccurrencePattern",
    "OccurrenceDatum",
    "Plane",
    "Polygon2D",
    "Rectangle2D",
    "RoundedRectangle2D",
    "Ellipse2D",
    "RegularPolygon2D",
    "SlotArcCenter2D",
    "SlotArcThreePoint2D",
    "SlotCenterPoint2D",
    "SlotCenterToCenter2D",
    "SlotOverall2D",
    "Text2D",
    "Reference",
    "ScalePivot",
    "Sketch",
    "SketchChain",
    "OpenSketchChain",
    "SketchPattern",
    "SketchProfileSelection",
    "Sphere",
    "TaperedBox",
    "Torus",
    "ToObject",
    "Tube",
    "RectTube",
    "OvalTube",
    "Vector",
    "grow",
    "shrink",
    "cadmath",
    "assembly",
    "component",
    "cut",
    "feature",
    "half",
    "midpoint",
    "num",
]
