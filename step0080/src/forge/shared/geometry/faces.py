"""Cardinal native planar surface selectors."""

from enum import Enum


class Faces(Enum):
    """Select an outward planar normal in the owning component's frame."""

    TOP = "top"
    BOTTOM = "bottom"
    LEFT = "left"
    RIGHT = "right"
    FRONT = "front"
    BACK = "back"
