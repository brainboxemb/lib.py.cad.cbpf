"""Public sphere primitive."""

from forge.frontend.primitives3d.shape import Shape
from forge.ir import ShapeIR, SphereIR
from forge.shared.geometry import Anchor


class Sphere(Shape):
    """A sphere centered by default, with a bounds anchor."""

    def __init__(
        self,
        radius: float,
        *,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a sphere without executing geometry.

        Args:
            radius: Positive radius in millimeters.
            anchor: Bounds datum placed at the local origin.
            name: Optional authored body name.
        """
        super().__init__(ShapeIR(SphereIR(radius), anchor=anchor, name=name))
