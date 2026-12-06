"""Public ring torus primitive."""

from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.primitives3d.shape import Shape
from cbpf.ir import ShapeIR, TorusIR
from cbpf.shared.geometry import Anchor


class Torus(Shape):
    """A native ring torus around Z with an oriented bounds anchor."""

    def __init__(
        self,
        *,
        major: Scalar,
        minor: Scalar,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a torus intent.

        Args:
            major: Radius from the axis to the tube center.
            minor: Positive tube radius smaller than major.
            anchor: Bounds datum at the local origin.
            name: Optional authored body name.
        """
        super().__init__(
            ShapeIR(
                TorusIR(dimension_value(major), dimension_value(minor)),
                anchor=anchor,
                name=name,
            )
        )
