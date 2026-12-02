"""Backend-independent Python CAD interface."""

from forge import cadmath
from forge.frontend import (
    ArcBy,
    ArcTo,
    Box,
    Circle2D,
    Close,
    Component,
    Cylinder,
    Down,
    Left,
    LineBy,
    LineTo,
    Path2D,
    Polygon2D,
    Rectangle2D,
    Right,
    Sketch,
    SketchPattern,
    SketchProfileSelection,
    Sphere,
    Start,
    Up,
)
from forge.frontend.component import ChildReference, Occurrence, component
from forge.frontend.feature import Feature, feature
from forge.frontend.parameters import Parameter, half, midpoint, num
from forge.ir.shape import Face, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis, Direction, Edges, Faces, Plane, Vector

# Cardinal selectors share the existing Anchor composition vocabulary.
TOP, BOTTOM = Anchor.TOP, Anchor.BOTTOM
LEFT, RIGHT = Anchor.LEFT, Anchor.RIGHT
FRONT, BACK = Anchor.FRONT, Anchor.BACK

__all__ = [
    "TOP", "BOTTOM", "LEFT", "RIGHT", "FRONT", "BACK",
    "ArcBy",
    "ArcTo",
    "Close",
    "Down",
    "Left",
    "LineBy",
    "LineTo",
    "Path2D",
    "Right",
    "Start",
    "Up",
    "Anchor",
    "Axis",
    "Box",
    "ChildReference",
    "Circle2D",
    "Component",
    "Cylinder",
    "Direction",
    "Face",
    "Edges",
    "Faces",
    "ForgeError",
    "Feature",
    "Parameter",
    "Occurrence",
    "Plane",
    "Polygon2D",
    "Rectangle2D",
    "Reference",
    "Sketch",
    "SketchPattern",
    "SketchProfileSelection",
    "Sphere",
    "Vector",
    "cadmath",
    "component",
    "feature",
    "half",
    "midpoint",
    "num",
]
