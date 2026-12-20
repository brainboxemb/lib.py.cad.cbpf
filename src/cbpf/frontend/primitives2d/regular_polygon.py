"""Public regular polygon primitive."""

from cbpf.frontend.construction.primitives2d import regular_polygon
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class RegularPolygon2D(Shape2D):
    """Create a regular polygon with fixed even side count."""

    def __init__(
        self,
        *,
        sides: int,
        across_flats: Scalar | None = None,
        across_corners: Scalar | None = None,
    ) -> None:
        """Specify exactly one opposing flats or corners dimension in mm."""
        super().__init__(
            regular_polygon(
                sides=sides,
                across_flats=across_flats,
                across_corners=across_corners,
            )
        )
