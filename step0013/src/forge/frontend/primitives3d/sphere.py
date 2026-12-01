"""Public sphere primitive."""

from forge.frontend.primitives3d.shape import Shape
from forge.shared.geometry import Anchor
from forge.ir import ShapeIR, SphereIR


class Sphere(Shape):
    """A sphere centered by default, with a bounds anchor."""

    def __init__(self, radius: float, *, anchor: Anchor | str = Anchor.CENTER) -> None:
        """Create a sphere without executing geometry.

        Args:
            radius: Positive radius in millimeters.
            anchor: Bounds datum placed at the local origin.
        """
        super().__init__(ShapeIR(SphereIR(radius), anchor=anchor))
