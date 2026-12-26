"""Public rectangle primitive."""

from cbpf.frontend.construction.primitives2d import rectangle
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class Rectangle2D(Shape2D):
    """Create one centered rectangle, optionally in an active sketch."""

    def __init__(self, length: Scalar, width: Scalar) -> None:
        """Register a rectangle with positive local X and Y dimensions.

        Args:
            length: Local X size in mm.
            width: Local Y size in mm.
        """
        super().__init__(rectangle(length, width))
