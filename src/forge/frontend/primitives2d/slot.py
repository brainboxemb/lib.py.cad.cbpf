"""Public production-compatible straight slot constructors."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import StraightSlot2DIR


class SlotCenterToCenter2D(Shape2D):
    """A straight slot between two semicircle centers."""

    def __init__(
        self, p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use two cap centers and the full slot width."""
        super().__init__(
            StraightSlot2DIR(
                "center_to_center",
                (dimension_value(p0[0]), dimension_value(p0[1])),
                (dimension_value(p1[0]), dimension_value(p1[1])),
                dimension_value(width),
            )
        )


class SlotOverall2D(Shape2D):
    """A straight slot defined by its two overall endpoints."""

    def __init__(
        self, p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use overall axial ends and the full slot width."""
        super().__init__(
            StraightSlot2DIR(
                "overall",
                (dimension_value(p0[0]), dimension_value(p0[1])),
                (dimension_value(p1[0]), dimension_value(p1[1])),
                dimension_value(width),
            )
        )


class SlotCenterPoint2D(Shape2D):
    """A straight slot defined by its midpoint and one cap center."""

    def __init__(
        self, center: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use the midpoint, one semicircle center and full slot width."""
        super().__init__(
            StraightSlot2DIR(
                "center_point",
                (dimension_value(center[0]), dimension_value(center[1])),
                (dimension_value(end[0]), dimension_value(end[1])),
                dimension_value(width),
            )
        )
