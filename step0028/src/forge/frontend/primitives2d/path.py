"""Normalize declarative path elements to the shared contour IR."""

import math
from collections.abc import Sequence

from forge.frontend.primitives2d.contour import Contour2D, allocate_names
from forge.frontend.primitives2d.path_elements import (
    ArcBy,
    ArcTo,
    Close,
    LineBy,
    LineTo,
    Start,
)
from forge.ir.sketch import (
    ArcThroughSegmentIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
)
from forge.shared.diagnostics import ForgeError

PathElement = Start | LineTo | LineBy | ArcTo | ArcBy | Close
Point = tuple[float, float]


class Path2D(Contour2D):
    """Create one closed contour from declarative connected elements."""

    def __init__(self, elements: Sequence[PathElement]) -> None:
        """Create a closed path.

        Args:
            elements: Ordered Start, line/arc elements and final Close.
        """
        super().__init__(_normalize(elements))


def _normalize(elements: Sequence[PathElement]) -> ContourIR:
    if len(elements) < 3:
        raise _invalid("Path requires Start, segments and Close.")
    start, close = elements[0], elements[-1]
    if not isinstance(start, Start) or not isinstance(close, Close):
        raise _invalid("Path requires Start, segments and Close.")
    points = [_point((start.x, start.y))]
    radii: list[float | None] = [start.radius]
    kinds: list[str] = []
    labels: list[str | None] = []
    through_points: list[Point | None] = []
    for element in elements[1:-1]:
        current = points[-1]
        through: Point | None = None
        if isinstance(element, (LineTo, LineBy)):
            if element.radius is not None:
                if radii[-1] is not None:
                    raise _invalid("Corner radius is already specified.")
                radii[-1] = element.radius
            endpoint = (
                _point((element.x, element.y))
                if isinstance(element, LineTo)
                else _add(current, _point((element.dx, element.dy)))
            )
        elif isinstance(element, (ArcTo, ArcBy)):
            endpoint, through = _point(element.end), _point(element.through)
            if isinstance(element, ArcBy):
                endpoint, through = _add(current, endpoint), _add(current, through)
        else:
            raise _invalid("Only line and arc elements may occur inside a path.")
        kinds.append("arc" if through is not None else "line")
        labels.append(element.name)
        through_points.append(through)
        points.append(endpoint)
        radii.append(None)
    if points[-1] == points[0]:
        if close.name is not None or close.radius is not None:
            raise _invalid("An already closed path has no closing line.")
        points.pop()
        radii.pop()
    else:
        radii[-1] = close.radius
        kinds.append("line")
        labels.append(close.name)
        through_points.append(None)
    vertex_names = allocate_names(
        ("vertex",) * len(points), (start.name, *((None,) * (len(points) - 1)))
    )
    segment_names = allocate_names(kinds, labels)
    return ContourIR(
        tuple(
            ContourVertexIR(point, name, radius)
            for point, name, radius in zip(points, vertex_names, radii, strict=True)
        ),
        tuple(
            LineSegmentIR(name)
            if through is None
            else ArcThroughSegmentIR(name, through)
            for name, through in zip(segment_names, through_points, strict=True)
        ),
    )


def _point(value: object) -> Point:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise _invalid("Expected an XY point.")
    x, y = value
    if not all(
        isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
        for v in (x, y)
    ):
        raise _invalid("Expected finite XY coordinates.")
    return float(x), float(y)


def _add(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
