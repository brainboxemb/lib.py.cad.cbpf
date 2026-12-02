"""Public cone and frustum primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives3d.shape import Shape
from forge.ir import ConeIR, ShapeIR
from forge.shared.geometry import Anchor, Axis, Vector


class Cone(Shape):
    """A cone or frustum centered on its oriented bounds by default."""

    def __init__(
        self,
        *,
        d: Scalar,
        h: Scalar,
        top_d: Scalar = 0,
        axis: Axis | Vector | str = Axis.Z,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a native cone or frustum intent.

        Args:
            d: Positive base diameter in millimeters.
            h: Positive axial height in millimeters.
            top_d: Nonnegative top diameter; zero forms an apex.
            axis: Direction from base to top.
            anchor: Oriented Cartesian bounds datum.
            name: Optional authored body name.
        """
        super().__init__(
            ShapeIR(
                ConeIR(
                    dimension_value(d), dimension_value(h), dimension_value(top_d), axis
                ),
                anchor=anchor,
                name=name,
            )
        )
