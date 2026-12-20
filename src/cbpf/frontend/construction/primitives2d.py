"""Convert planar constructor arguments into typed, unregistered IR."""

from typing import Literal

from cbpf.frontend.parameters import Scalar, dimension_value, round_dimension
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.sketch import (
    Circle2DIR,
    CurvedSlot2DIR,
    Ellipse2DIR,
    Rectangle2DIR,
    RegularPolygon2DIR,
    RoundedRectangle2DIR,
    StraightSlot2DIR,
    Text2DIR,
)


def circle(*, d: Scalar | None, r: Scalar | None) -> Circle2DIR:
    """Resolve the supplied radius or diameter."""
    return Circle2DIR(round_dimension(r, d))


def rectangle(length: Scalar, width: Scalar) -> Rectangle2DIR:
    """Prepare a centered rectangle."""
    return Rectangle2DIR(dimension_value(length), dimension_value(width))


def ellipse(length: Scalar, width: Scalar) -> Ellipse2DIR:
    """Prepare a centered ellipse."""
    return Ellipse2DIR(dimension_value(length), dimension_value(width))


def rounded_rectangle(
    length: Scalar, width: Scalar, *, radius: Scalar
) -> RoundedRectangle2DIR:
    """Prepare a rectangle with four equal corner radii."""
    return RoundedRectangle2DIR(
        dimension_value(length), dimension_value(width), dimension_value(radius)
    )


def regular_polygon(
    *, sides: int, across_flats: Scalar | None, across_corners: Scalar | None
) -> RegularPolygon2DIR:
    """Prepare a regular polygon from one supplied dimension."""
    return RegularPolygon2DIR(
        sides,
        None if across_flats is None else dimension_value(across_flats),
        None if across_corners is None else dimension_value(across_corners),
    )


def straight_slot(
    mode: Literal["center_to_center", "overall", "center_point"],
    p0: tuple[Scalar, Scalar],
    p1: tuple[Scalar, Scalar],
    width: Scalar,
) -> StraightSlot2DIR:
    """Prepare a straight slot with its original endpoint convention."""
    return StraightSlot2DIR(mode, _point(p0), _point(p1), dimension_value(width))


def three_point_slot(
    start: tuple[Scalar, Scalar],
    through: tuple[Scalar, Scalar],
    end: tuple[Scalar, Scalar],
    width: Scalar,
) -> CurvedSlot2DIR:
    """Prepare a curved slot from its three authored points."""
    return CurvedSlot2DIR(
        "arc_three_point",
        _point(start),
        dimension_value(width),
        through=_point(through),
        end=_point(end),
    )


def center_slot(
    center: tuple[Scalar, Scalar],
    start: tuple[Scalar, Scalar],
    width: Scalar,
    *,
    end: tuple[Scalar, Scalar] | None,
    sweep: Scalar | None,
) -> CurvedSlot2DIR:
    """Prepare a curved slot from its center and end or sweep."""
    return CurvedSlot2DIR(
        "arc_center",
        _point(start),
        dimension_value(width),
        center=_point(center),
        end=_point(end) if end is not None else None,
        sweep=dimension_value(sweep) if sweep is not None else None,
    )


def text_entity(text: str, height: Scalar, font: str) -> Text2DIR:
    """Prepare literal text; the public constructor checks sketch ownership."""
    return Text2DIR(text, dimension_value(height), font)


def _point(point: tuple[Scalar, Scalar]) -> tuple[ScalarValue, ScalarValue]:
    """Convert both coordinates without evaluating parameter expressions."""
    return dimension_value(point[0]), dimension_value(point[1])
