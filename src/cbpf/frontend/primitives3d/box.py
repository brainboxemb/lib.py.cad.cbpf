"""Public CAD primitives."""

from cbpf.frontend.construction.primitives3d import box
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.shared.geometry import Anchor


class Box(Shape3D):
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
        super().__init__(box(length, width, height, anchor=anchor, name=name))
