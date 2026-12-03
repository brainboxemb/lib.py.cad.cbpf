"""Public rounded rectangle primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import RoundedRectangle2DIR


class RoundedRectangle2D(Shape2D):
    """Create one centered rectangle with four equal corner radii."""

    def __init__(self, length: Scalar, width: Scalar, *, radius: Scalar) -> None:
        """Local X size, local Y size and positive corner radius in mm."""
        super().__init__(
            RoundedRectangle2DIR(
                dimension_value(length), dimension_value(width), dimension_value(radius)
            )
        )
