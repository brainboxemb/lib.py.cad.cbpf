"""Public production-compatible straight slot constructors."""

from cbpf.frontend.construction.primitives2d import (
    center_slot,
    straight_slot,
    three_point_slot,
)
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D


class SlotCenterToCenter2D(Shape2D):
    """A straight slot between two semicircle centers."""

    def __init__(
        self, p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use two cap centers and the full slot width."""
        super().__init__(straight_slot("center_to_center", p0, p1, width))


class SlotOverall2D(Shape2D):
    """A straight slot defined by its two overall endpoints."""

    def __init__(
        self, p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use overall axial ends and the full slot width."""
        super().__init__(straight_slot("overall", p0, p1, width))


class SlotCenterPoint2D(Shape2D):
    """A straight slot defined by its midpoint and one cap center."""

    def __init__(
        self, center: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], width: Scalar
    ) -> None:
        """Use the midpoint, one semicircle center and full slot width."""
        super().__init__(straight_slot("center_point", center, end, width))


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
        super().__init__(three_point_slot(start, through, end, width))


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
        super().__init__(center_slot(center, start, width, end=end, sweep=sweep))
