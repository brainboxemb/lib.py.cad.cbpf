"""Public cylinder primitive."""

from forge.frontend.primitives3d.shape import Shape
from forge.shared.geometry import Anchor, Axis, Vector
from forge.ir import CylinderIR, ShapeIR


class Cylinder(Shape):
    """A cylinder centered by default, with an oriented bounds anchor."""

    def __init__(
        self,
        *,
        d: float,
        h: float,
        axis: Axis | Vector | str = Axis.Z,
        anchor: Anchor | str = Anchor.CENTER,
    ) -> None:
        """Create a cylinder without executing geometry.

        Args:
            d: Positive diameter in millimeters.
            h: Positive axial height in millimeters.
            axis: Principal Axis, uppercase axis token or nonzero Cartesian Vector.
            anchor: Bounds datum selected after orientation.
        """
        super().__init__(ShapeIR(CylinderIR(d, h, axis), anchor=anchor))
