"""Public CAD primitives."""

from forge.frontend.shapes.shape import Shape
from forge.ir import BoxIR, ShapeIR


class Box(Shape):
    """A rectangular solid intent, centered at the origin in X, Y and Z.

    Dimensions are in millimeters. Construction does not execute geometry.
    """

    def __init__(self, length: float, width: float, height: float) -> None:
        """Create a box intent.

        Args:
            length: Positive dimension along X.
            width: Positive dimension along Y.
            height: Positive dimension along Z.

        Raises:
            ForgeError: A dimension is not a finite positive number.
        """
        super().__init__(ShapeIR(BoxIR(length, width, height)))
