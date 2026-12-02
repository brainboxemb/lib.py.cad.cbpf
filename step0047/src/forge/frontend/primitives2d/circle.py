"""Public circle primitive."""

from forge.frontend.parameters import Scalar, round_dimension
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import Circle2DIR


class Circle2D(Shape2D):
    """Create one centered circle, optionally in an active sketch."""

    def __init__(self, *, d: Scalar | None = None, r: Scalar | None = None) -> None:
        """Register a circle.

        Args:
            d: Positive diameter in mm; alternative to r.
            r: Positive radius in mm; alternative to d.
        """
        super().__init__(Circle2DIR(round_dimension(r, d)))
