"""Backend-independent Python CAD interface."""

from forge.frontend import (
    Box,
    Circle2D,
    Component,
    Cylinder,
    Polygon2D,
    Rectangle2D,
    Sketch,
    Sphere,
)
from forge.frontend.component import ChildReference, Occurrence, component
from forge.ir.shape import Face, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis, Direction, Faces, Plane, Vector

__all__ = [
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
    "Occurrence",
    "Plane",
    "Polygon2D",
    "Rectangle2D",
    "Reference",
    "Sketch",
    "Sphere",
    "Vector",
    "component",
]
