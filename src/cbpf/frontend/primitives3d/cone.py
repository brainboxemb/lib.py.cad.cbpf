"""Public cone and frustum primitive."""

from cbpf.frontend.construction.primitives3d import cone
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape3d import Shape3D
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
            cone(
                d=d,
                r=r,
                h=h,
                top_d=top_d,
                top_r=top_r,
                axis=axis,
                anchor=anchor,
                name=name,
            )
        )
