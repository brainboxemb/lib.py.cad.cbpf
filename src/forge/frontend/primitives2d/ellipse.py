"""Public ellipse primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import Ellipse2DIR


class Ellipse2D(Shape2D):
    """Create one centered exact ellipse."""

    def __init__(self, length: Scalar, width: Scalar) -> None:
        """Local X and Y diameters in mm; use Circle2D for equal dimensions."""
        super().__init__(Ellipse2DIR(dimension_value(length), dimension_value(width)))
