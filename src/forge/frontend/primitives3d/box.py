"""Public CAD primitives."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives3d.shape import Shape
from forge.ir import BoxIR, ShapeIR
from forge.shared.geometry import Anchor


class Box(Shape):
    """A rectangular solid intent, centered by default.

    Dimensions are in millimeters. Construction does not execute geometry.
    """

    def __init__(
        self,
        length: Scalar,
        width: Scalar,
        height: Scalar,
        *,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a box intent.

        Args:
            length: Positive dimension along X.
            width: Positive dimension along Y.
            height: Positive dimension along Z.
            anchor: Bounds datum placed at the local origin.
            name: Optional authored body name.

        Raises:
            ForgeError: A dimension is not a finite positive number.
        """
        super().__init__(
            ShapeIR(
                BoxIR(
                    dimension_value(length),
                    dimension_value(width),
                    dimension_value(height),
                ),
                anchor=anchor,
                name=name,
            )
        )
