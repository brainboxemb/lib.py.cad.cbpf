"""Public circle primitive."""

from cbpf.frontend.construction.primitives2d import circle
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class Circle2D(Shape2D):
    """Create one centered circle, optionally in an active sketch."""

    def __init__(self, *, d: Scalar | None = None, r: Scalar | None = None) -> None:
        """Register a circle.

        Args:
            d: Positive diameter in mm; alternative to r.
            r: Positive radius in mm; alternative to d.
        """
        super().__init__(circle(d=d, r=r))
