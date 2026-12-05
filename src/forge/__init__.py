"""Backend-independent Python CAD interface."""

from forge import cadmath
from forge.frontend import (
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
from forge.frontend.axis_line import AxisLine
from forge.frontend.components.component import (
    ChildReference,
    Occurrence,
    assembly,
    component,
)
from forge.frontend.features.feature import Feature, feature
from forge.frontend.loft import Loft
from forge.frontend.parameters import Parameter, half, midpoint, num
from forge.frontend.presentation import Material
from forge.frontend.primitives3d import (
    CounterboreHole,
    CountersinkHole,
    Hole,
    PlacedHole,
    ThreadedHole,
)
from forge.frontend.primitives3d.plastic import (
    Boss,
    Lip,
    PlacedPlasticFeature,
    PlasticFeature,
    Rest,
    SnapFit,
)
from forge.ir.component import OccurrenceDatum
from forge.ir.shape import Face, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis, Direction, Edges, Faces, Plane, Vector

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
    "Assembly",
    "Axis",
    "AxisLine",
    "Box",
    "ChildReference",
    "Circle2D",
    "Component",
    "Cone",
    "Cylinder",
    "Direction",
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
    "ForgeError",
    "Feature",
    "Material",
    "Parameter",
    "Occurrence",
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
    "Sketch",
    "SketchChain",
    "OpenSketchChain",
    "SketchPattern",
    "SketchProfileSelection",
    "Sphere",
    "TaperedBox",
    "Torus",
    "Tube",
    "RectTube",
    "OvalTube",
    "Vector",
    "cadmath",
    "assembly",
    "component",
    "feature",
    "half",
    "midpoint",
    "num",
]
