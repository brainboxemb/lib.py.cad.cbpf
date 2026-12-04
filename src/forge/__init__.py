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
    Sphere,
    Start,
    Up,
)
from forge.frontend.component import ChildReference, Occurrence, component
from forge.frontend.parameters import Parameter, half, midpoint, num
from forge.ir.shape import Face, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis, Direction, Faces, Plane, Vector

__all__ = [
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
    "Faces",
    "ForgeError",
    "Parameter",
    "Occurrence",
    "Plane",
    "Polygon2D",
    "Rectangle2D",
    "Reference",
    "Sketch",
    "Sphere",
    "Vector",
    "cadmath",
    "component",
    "half",
    "midpoint",
    "num",
]
