"""Public CAD primitives."""

from forge.frontend.primitives3d.shape import Shape
from forge.shared.geometry import Anchor
from forge.ir import BoxIR, ShapeIR


class Box(Shape):
    """A rectangular solid intent, centered by default.

    Dimensions are in millimeters. Construction does not execute geometry.
    """

    def __init__(
        self,
        length: float,
        width: float,
        height: float,
        *,
        anchor: Anchor | str = Anchor.CENTER,
    ) -> None:
        """Create a box intent.

        Args:
            length: Positive dimension along X.
            width: Positive dimension along Y.
            height: Positive dimension along Z.
            anchor: Bounds datum placed at the local origin.

        Raises:
            ForgeError: A dimension is not a finite positive number.
        """
        super().__init__(ShapeIR(BoxIR(length, width, height), anchor=anchor))
