"""Public sphere primitive."""

from cbpf.frontend.construction.primitives3d import sphere
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.shared.geometry import Anchor


class Sphere(Shape3D):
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
        super().__init__(sphere(radius, r=r, d=d, anchor=anchor, name=name))
