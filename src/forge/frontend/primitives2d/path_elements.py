"""Typed declarative path authoring elements."""

import math
from dataclasses import dataclass

from forge.frontend.parameters import Expression, Scalar, dimension_value
from forge.ir.dimensions import positive_scalar_dimension
from forge.ir.scalar import ScalarIR, add_scalar, scalar_value
from forge.shared.diagnostics import ForgeError

Point = tuple[float | ScalarIR, float | ScalarIR]


@dataclass(frozen=True)
class _NormalizedSegment:
    """One exact endpoint and optional arc/transition intent."""

    end: Point
    name: str | None
    through: Point | None = None
    radius: float | ScalarIR | None = None


class Start:
    """Set the initial sketch-local point."""

    def __init__(
        self,
        x: Scalar,
        y: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Set the initial sketch-local point.

        Args:
            x: Absolute X coordinate in mm.
            y: Absolute Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic vertex name.
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.name = name


class LineTo:
    """Draw a line to an absolute sketch-local point."""

    def __init__(
        self,
        x: Scalar,
        y: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Draw a line to an absolute sketch-local point.

        Args:
            x: Absolute X coordinate in mm.
            y: Absolute Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic segment name.
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.name = name


    def _normalize_from(self, current: Point) -> _NormalizedSegment:
        radius = dimension_value(self.radius) if self.radius is not None else None
        return _NormalizedSegment(_point((self.x, self.y)), self.name, radius=radius)

class LineBy:
    """Draw a line by a relative XY displacement."""

    def __init__(
        self,
        dx: Scalar,
        dy: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Draw a line by a relative XY displacement.

        Args:
            dx: Relative X coordinate in mm.
            dy: Relative Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic segment name.
        """
        self.dx = dx
        self.dy = dy
        self.radius = radius
        self.name = name


    def _normalize_from(self, current: Point) -> _NormalizedSegment:
        radius = dimension_value(self.radius) if self.radius is not None else None
        end = _add(current, _point((self.dx, self.dy)))
        return _NormalizedSegment(end, self.name, radius=radius)

class Right(LineBy):
    """Draw a relative line right along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(distance, 0, radius=radius, name=name)


class Left(LineBy):
    """Draw a relative line left along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(-distance, 0, radius=radius, name=name)


class Up(LineBy):
    """Draw a relative line up along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(0, distance, radius=radius, name=name)


class Down(LineBy):
    """Draw a relative line down along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(0, -distance, radius=radius, name=name)


class ArcTo:
    """Draw an exact circular arc through absolute coordinates."""

    def __init__(
        self,
        *,
        through: tuple[Scalar, Scalar],
        end: tuple[Scalar, Scalar],
        name: str | None = None,
    ) -> None:
        """Define an arc through a point and ending at a point.

        Args:
            through: Absolute XY point on the arc.
            end: Absolute XY endpoint.
            name: Optional semantic arc name.
        """
        self.through = through
        self.end = end
        self.name = name


    def _normalize_from(self, current: Point) -> _NormalizedSegment:
        end, through = _point(self.end), _point(self.through)
        return _NormalizedSegment(end, self.name, through)

class ArcBy:
    """Draw an exact circular arc through relative coordinates."""

    def __init__(
        self,
        *,
        through: tuple[Scalar, Scalar],
        end: tuple[Scalar, Scalar],
        name: str | None = None,
    ) -> None:
        """Define an arc through a point and ending at a point.

        Args:
            through: Relative XY point on the arc.
            end: Relative XY endpoint.
            name: Optional semantic arc name.
        """
        self.through = through
        self.end = end
        self.name = name


    def _normalize_from(self, current: Point) -> _NormalizedSegment:
        end, through = _point(self.end), _point(self.through)
        return _NormalizedSegment(
            _add(current, end), self.name, _add(current, through)
        )

class Close:
    """Close the path with a straight segment if necessary."""

    def __init__(
        self, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Close the path.

        Args:
            radius: Optional rounding into the closing line.
            name: Optional closing line name.
        """
        self.radius = radius
        self.name = name


def _point(value: object) -> Point:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise _invalid("Expected an XY point.")
    x, y = value
    if not all(
        isinstance(v, (int, float, Expression)) and not isinstance(v, bool)
        for v in (x, y)
    ):
        raise _invalid("Expected finite XY coordinates.")
    assert isinstance(x, (int, float, Expression))
    assert isinstance(y, (int, float, Expression))
    result = (dimension_value(x), dimension_value(y))
    if not all(math.isfinite(v) for v in _initial_point(result)):
        raise _invalid("Expected finite XY coordinates.")
    return result


def _add(a: Point, b: Point) -> Point:
    return add_scalar(a[0], b[0]), add_scalar(a[1], b[1])


def _initial_point(point: Point) -> tuple[float, float]:
    return scalar_value(point[0]), scalar_value(point[1])


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
