"""Public sphere primitive."""

from forge.frontend.shapes.shape import Shape
from forge.ir import ShapeIR, SphereIR


class Sphere(Shape):
    """A sphere centered on its local XYZ origin in millimeters."""

    def __init__(self, radius: float) -> None:
        """Create a sphere without executing geometry.

        Args:
            radius: Positive radius in millimeters.
        """
        super().__init__(ShapeIR(SphereIR(radius)))
