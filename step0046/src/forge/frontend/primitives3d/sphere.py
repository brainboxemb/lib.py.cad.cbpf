"""Public sphere primitive."""

from forge.frontend.parameters import Scalar, round_dimension
from forge.frontend.primitives3d.shape import Shape
from forge.ir import ShapeIR, SphereIR
from forge.shared.diagnostics import invalid_dimension
from forge.shared.geometry import Anchor


class Sphere(Shape):
    """A sphere centered by default, with a bounds anchor."""

    def __init__(
        self,
        radius: Scalar | None = None,
        *,
        r: Scalar | None = None,
        d: Scalar | None = None,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a sphere without executing geometry.

        Args:
            radius: Legacy positional or keyword radius in millimeters.
            r: Positive radius; alternative to radius and d.
            d: Positive diameter; alternative to radius and r.
            anchor: Bounds datum placed at the local origin.
            name: Optional authored body name.
        """
        if radius is not None and r is not None:
            raise invalid_dimension("size", "only one of radius, r or d")
        size = round_dimension(radius if radius is not None else r, d, as_radius=True)
        super().__init__(ShapeIR(SphereIR(size), anchor=anchor, name=name))
