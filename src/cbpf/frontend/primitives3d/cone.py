"""Public cone and frustum primitive."""

from cbpf.frontend.parameters import Scalar, dimension_value, round_dimension
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir import ConeIR, Shape3DIR
from cbpf.shared.geometry import Anchor, Axis, Vector


class Cone(Shape3D):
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
            Shape3DIR(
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
