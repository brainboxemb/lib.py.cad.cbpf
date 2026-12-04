"""Public regular polygon primitive."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import RegularPolygon2DIR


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
            RegularPolygon2DIR(
                sides,
                None if across_flats is None else dimension_value(across_flats),
                None if across_corners is None else dimension_value(across_corners),
            )
        )
