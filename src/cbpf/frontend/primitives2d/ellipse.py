"""Public ellipse primitive."""

from cbpf.frontend.construction.primitives2d import ellipse
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class Ellipse2D(Shape2D):
    """Create one centered exact ellipse."""

    def __init__(self, length: Scalar, width: Scalar) -> None:
        """Local X and Y diameters in mm; use Circle2D for equal dimensions."""
        super().__init__(ellipse(length, width))
