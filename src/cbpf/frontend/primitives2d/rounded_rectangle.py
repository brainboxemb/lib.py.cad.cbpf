"""Public rounded rectangle primitive."""

from cbpf.frontend.construction.primitives2d import rounded_rectangle
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class RoundedRectangle2D(Shape2D):
    """Create one centered rectangle with four equal corner radii."""

    def __init__(self, length: Scalar, width: Scalar, *, radius: Scalar) -> None:
        """Local X size, local Y size and positive corner radius in mm."""
        super().__init__(rounded_rectangle(length, width, radius=radius))
