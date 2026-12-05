"""Normalize declarative path elements to the shared contour IR."""

from collections.abc import Sequence

from forge.frontend.coordinates import point2d
from forge.frontend.parameters import dimension_value
from forge.frontend.primitives2d.contour import Contour2D, allocate_names
from forge.frontend.primitives2d.path_elements import (
    ArcBy,
    ArcTo,
    Close,
    LineBy,
    LineTo,
    NormalizedSegment,
    Start,
)
from forge.ir.parameter import same_scalar_expression
from forge.ir.primitives2d.profile import invalid_contour, numeric_point
from forge.ir.scalar import ScalarIR
from forge.ir.sketch import (
    ArcThroughSegmentIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
)

PathElement = Start | LineTo | LineBy | ArcTo | ArcBy | Close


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
        raise invalid_contour("Path requires Start, segments and Close.")
    start, close = elements[0], elements[-1]
    if not isinstance(start, Start) or not isinstance(close, Close):
        raise invalid_contour("Path requires Start, segments and Close.")
    points = [point2d((start.x, start.y))]
    radii: list[float | ScalarIR | None] = [
        dimension_value(start.radius) if start.radius is not None else None
    ]
    segments: list[NormalizedSegment] = []
    for element in elements[1:-1]:
        if not isinstance(element, (LineTo, LineBy, ArcTo, ArcBy)):
            raise invalid_contour("Only line and arc elements may occur inside a path.")
        if (
            isinstance(element, (LineTo, LineBy))
            and element.radius is not None
            and radii[-1] is not None
        ):
            raise invalid_contour("Corner radius is already specified.")
        segment = element._normalize_from(points[-1])
        if segment.radius is not None:
            radii[-1] = segment.radius
        segments.append(segment)
        points.append(segment.end)
        radii.append(None)
    if numeric_point(points[-1]) == numeric_point(points[0]):
        if not all(
            same_scalar_expression(a, b)
            for a, b in zip(points[-1], points[0], strict=True)
        ):
            raise invalid_contour(
                "Symbolic coincident endpoints require identical expressions."
            )
        if close.name is not None or close.radius is not None:
            raise invalid_contour("An already closed path has no closing line.")
        points.pop()
        radii.pop()
    else:
        radii[-1] = dimension_value(close.radius) if close.radius is not None else None
        segments.append(NormalizedSegment(points[0], close.name))
    vertex_names = allocate_names(
        ("vertex",) * len(points), (start.name, *((None,) * (len(points) - 1)))
    )
    segment_names = allocate_names(
        tuple("arc" if segment.through is not None else "line" for segment in segments),
        tuple(segment.name for segment in segments),
    )
    return ContourIR(
        tuple(
            ContourVertexIR(point, name, radius)
            for point, name, radius in zip(points, vertex_names, radii, strict=True)
        ),
        tuple(
            LineSegmentIR(name)
            if segment.through is None
            else ArcThroughSegmentIR(name, segment.through)
            for name, segment in zip(segment_names, segments, strict=True)
        ),
    )
