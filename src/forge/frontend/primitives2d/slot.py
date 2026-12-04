"""Public production-compatible straight slot constructors."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import CurvedSlot2DIR, StraightSlot2DIR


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


class SlotArcThreePoint2D(Shape2D):
    """A curved slot whose centreline passes through three points."""

    def __init__(
        self,
        start: tuple[Scalar, Scalar],
        through: tuple[Scalar, Scalar],
        end: tuple[Scalar, Scalar],
        width: Scalar,
    ) -> None:
        """Use three centreline points and the full slot width."""
        super().__init__(
            CurvedSlot2DIR(
                "arc_three_point",
                (dimension_value(start[0]), dimension_value(start[1])),
                dimension_value(width),
                through=(dimension_value(through[0]), dimension_value(through[1])),
                end=(dimension_value(end[0]), dimension_value(end[1])),
            )
        )


class SlotArcCenter2D(Shape2D):
    """A curved slot defined by its centre, start and end or sweep."""

    def __init__(
        self,
        center: tuple[Scalar, Scalar],
        start: tuple[Scalar, Scalar],
        width: Scalar,
        *,
        end: tuple[Scalar, Scalar] | None = None,
        sweep: Scalar | None = None,
    ) -> None:
        """Use exactly one end direction or positive counter-clockwise sweep."""
        super().__init__(
            CurvedSlot2DIR(
                "arc_center",
                (dimension_value(start[0]), dimension_value(start[1])),
                dimension_value(width),
                center=(dimension_value(center[0]), dimension_value(center[1])),
                end=(dimension_value(end[0]), dimension_value(end[1]))
                if end is not None
                else None,
                sweep=dimension_value(sweep) if sweep is not None else None,
            )
        )
