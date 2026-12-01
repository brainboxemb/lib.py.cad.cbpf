"""Public circle primitive."""

from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import Circle2DIR


class Circle2D(Shape2D):
    """Create one centered circle, optionally in an active sketch."""

    def __init__(self, *, d: float) -> None:
        """Register a circle.

        Args:
            d: Diameter in mm.
        """
        super().__init__(Circle2DIR(d))
