"""Public circle primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import Circle2DIR


class Circle2D(Shape2D):
    """Create one centered circle, optionally in an active sketch."""

    def __init__(self, *, d: Scalar) -> None:
        """Register a circle.

        Args:
            d: Diameter in mm.
        """
        super().__init__(Circle2DIR(dimension_value(d)))
