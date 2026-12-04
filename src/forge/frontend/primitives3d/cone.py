"""Public cone and frustum primitive."""

from forge.frontend.parameters import Scalar, dimension_value, round_dimension
from forge.frontend.primitives3d.shape import Shape
from forge.ir import ConeIR, ShapeIR
from forge.shared.geometry import Anchor, Axis, Vector


class Cone(Shape):
    """A cone or frustum centered on its oriented bounds by default."""

    def __init__(
        self,
        *,
        d: Scalar | None = None,
        r: Scalar | None = None,
        h: Scalar,
        top_d: Scalar | None = None,
        top_r: Scalar | None = None,
        axis: Axis | Vector | str = Axis.Z,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a native cone or frustum intent.

        Args:
            d: Positive base diameter in millimeters; alternative to r.
            r: Positive base radius in millimeters; alternative to d.
            h: Positive axial height in millimeters.
            top_d: Nonnegative top diameter; alternative to top_r.
            top_r: Nonnegative top radius; omission of both gives an apex.
            axis: Direction from base to top.
            anchor: Oriented Cartesian bounds datum.
            name: Optional authored body name.
        """
        super().__init__(
            ShapeIR(
                ConeIR(
                    round_dimension(r, d, label="base size"),
                    dimension_value(h),
                    round_dimension(top_r, top_d, allow_omitted=True, label="top size"),
                    axis,
                ),
                anchor=anchor,
                name=name,
            )
        )
