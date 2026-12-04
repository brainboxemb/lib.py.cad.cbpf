"""Public rectangle primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import Rectangle2DIR


class Rectangle2D(Shape2D):
    """Create one centered rectangle, optionally in an active sketch."""

    def __init__(self, length: Scalar, width: Scalar) -> None:
        """Register a rectangle with positive local X and Y dimensions.

        Args:
            length: Local X size in mm.
            width: Local Y size in mm.
        """
        super().__init__(Rectangle2DIR(dimension_value(length), dimension_value(width)))
