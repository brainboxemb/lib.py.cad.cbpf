"""Public cylinder primitive."""

from forge.frontend.shapes.shape import Shape
from forge.geometry import Axis, Vector
from forge.ir import CylinderIR, ShapeIR


class Cylinder(Shape):
    """A cylinder centered on its local XYZ origin in millimeters."""

    def __init__(
        self, *, d: float, h: float, axis: Axis | Vector | str = Axis.Z
    ) -> None:
        """Create a centered cylinder without executing geometry.

        Args:
            d: Positive diameter in millimeters.
            h: Positive axial height in millimeters.
            axis: Principal Axis, uppercase axis token or nonzero Cartesian Vector.
        """
        super().__init__(ShapeIR(CylinderIR(d, h, axis)))
