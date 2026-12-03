"""Public cylinder primitive."""

from forge.frontend.parameters import Scalar, dimension_value, round_dimension
from forge.frontend.primitives3d.shape import Shape
from forge.ir import CylinderIR, ShapeIR
from forge.shared.geometry import Anchor, Axis, Vector


class Cylinder(Shape):
    """A cylinder centered by default, with an oriented bounds anchor."""

    def __init__(
        self,
        *,
        d: Scalar | None = None,
        r: Scalar | None = None,
        h: Scalar,
        axis: Axis | Vector | str = Axis.Z,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a cylinder without executing geometry.

        Args:
            d: Positive diameter in millimeters; alternative to r.
            r: Positive radius in millimeters; alternative to d.
            h: Positive axial height in millimeters.
            axis: Principal Axis, uppercase axis token or nonzero Cartesian Vector.
            anchor: Bounds datum selected after orientation.
            name: Optional authored body name.
        """
        super().__init__(
            ShapeIR(
                CylinderIR(round_dimension(r, d), dimension_value(h), axis),
                anchor=anchor,
                name=name,
            )
        )
