"""Construct exact path connectivity from declarative or incremental input."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING

from cbpf.frontend.construction.sketch import _scope_error, active_sketch
from cbpf.frontend.coordinates import Point, point2d
from cbpf.frontend.parameters import Expression, Scalar, dimension_value
from cbpf.frontend.primitives2d.path_elements import (
    ArcBy,
    ArcTo,
    Close,
    LineBy,
    LineTo,
    NormalizedSegment,
    Start,
)
from cbpf.ir.parameter import same_scalar_expression
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.primitives2d.profile import invalid_contour, numeric_point
from cbpf.ir.scalar import ScalarIR
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from cbpf.frontend.primitives2d.path import Path2D
    from cbpf.frontend.sketches.sketch import Sketch

PathElement = Start | LineTo | LineBy | ArcTo | ArcBy | Close
PolygonPoint = (
    tuple[Scalar, Scalar]
    | tuple[Scalar, Scalar, Scalar]
    | tuple[str, tuple[Scalar, Scalar] | tuple[Scalar, Scalar, Scalar]]
)


class PathBuilder:
    """Owner-local builder for one connected open sketch chain."""

    def __init__(self, owner: Sketch, start: tuple[Scalar, Scalar]) -> None:
        """Start the chain at an authored sketch-local point."""
        self._owner = owner
        self._points: list[Point] = [point2d(start)]
        self._segments: list[LineSegmentIR | TangentArcSegmentIR] = []
        self._finished = False

    def line_to(self, end: tuple[Scalar, Scalar]) -> PathBuilder:
        """Append a straight segment to an absolute sketch-local point."""
        self._require_active()
        point = point2d(end)
        if numeric_point(point) == numeric_point(self._points[-1]):
            raise _scope_error("Open chain line must have nonzero length.")
        self._segments.append(LineSegmentIR(f"line{len(self._segments) + 1}"))
        self._points.append(point)
        return self

    def tangent_arc_to(self, end: tuple[Scalar, Scalar]) -> PathBuilder:
        """Append a tangent arc after a line, with a fixed numeric endpoint."""
        self._require_active()
        point = point2d(end)
        if (
            not self._segments
            or not isinstance(self._segments[-1], LineSegmentIR)
            or any(isinstance(value, ScalarIR) for value in point)
        ):
            raise _scope_error(
                "Tangent arc requires a preceding line and fixed endpoint."
            )
        if numeric_point(point) == numeric_point(self._points[-1]):
            raise _scope_error("Open chain arc must have nonzero length.")
        self._segments.append(TangentArcSegmentIR(f"arc{len(self._segments) + 1}"))
        self._points.append(point)
        return self

    def finish(self) -> Path2D:
        """Freeze this chain without inventing a closing segment."""
        self._require_active()
        from cbpf.frontend.primitives2d.path import Path2D

        intent = PathIR(
            tuple(PathVertexIR(point) for point in self._points),
            tuple(self._segments),
            closed=False,
        )
        result = Path2D._from_open(self._owner, self, intent)
        self._finished = True
        return result

    @property
    def finished(self) -> bool:
        """Whether the path was transferred to its sketch."""
        return self._finished

    @staticmethod
    def closed_path(elements: Sequence[PathElement]) -> PathIR:
        """Build a closed declarative path without registering it."""
        return _closed_path(elements)

    @staticmethod
    def polygon(points: Sequence[PolygonPoint]) -> PathIR:
        """Build a named closed polygon without registering it."""
        return _polygon(points)

    def _require_active(self) -> None:
        if (
            active_sketch() is not self._owner
            or self._owner._active_builder().chain is not self
            or self._finished
        ):
            raise _scope_error("Chain editing requires its active unfinished Sketch.")


def _closed_path(elements: Sequence[PathElement]) -> PathIR:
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
    vertex_names = _allocate_names(
        ("vertex",) * len(points), (start.name, *((None,) * (len(points) - 1)))
    )
    segment_names = _allocate_names(
        tuple("arc" if segment.through is not None else "line" for segment in segments),
        tuple(segment.name for segment in segments),
    )
    return PathIR(
        tuple(
            PathVertexIR(point, name, radius)
            for point, name, radius in zip(points, vertex_names, radii, strict=True)
        ),
        tuple(
            LineSegmentIR(name)
            if segment.through is None
            else ArcThroughSegmentIR(name, segment.through)
            for name, segment in zip(segment_names, segments, strict=True)
        ),
    )


def _polygon(points: Sequence[PolygonPoint]) -> PathIR:
    rows = tuple(points)
    vertex_labels: list[str | None] = []
    coordinates: list[tuple[Point, float | ScalarIR | None]] = []
    for row in rows:
        if not isinstance(row, (tuple, list)) or len(row) not in (2, 3):
            raise _invalid("Expected an XY vertex.")
        if isinstance(row[0], str):
            if len(row) != 2:
                raise _invalid("Expected a named vertex pair.")
            vertex_labels.append(row[0])
            coordinates.append(_point(row[1]))
        else:
            vertex_labels.append(None)
            coordinates.append(_point(row))
    vertices = _allocate_names(("vertex",) * len(rows), vertex_labels)
    segments = _allocate_names(("line",) * len(rows), vertex_labels)
    return PathIR(
        tuple(
            PathVertexIR(point, label, radius)
            for (point, radius), label in zip(coordinates, vertices, strict=True)
        ),
        tuple(LineSegmentIR(label) for label in segments),
    )


def _point(value: object) -> tuple[Point, float | ScalarIR | None]:
    if not isinstance(value, (tuple, list)) or len(value) not in (2, 3):
        raise _invalid("Expected an XY or XY-radius vertex.")
    if not all(
        isinstance(v, (int, float, Expression)) and not isinstance(v, bool)
        for v in value
    ):
        raise _invalid("Expected numeric coordinates and radius.")
    return (
        (dimension_value(value[0]), dimension_value(value[1])),
        dimension_value(value[2]) if len(value) == 3 else None,
    )


def _allocate_names(
    kinds: Sequence[str], explicit: Sequence[str | None]
) -> tuple[str, ...]:
    """Allocate deterministic names, reserving explicit names in advance."""
    if len(kinds) != len(explicit):
        raise _invalid("Expected a naming kind per element.")
    supplied = [name for name in explicit if name is not None]
    if any(not isinstance(name, str) or not name.strip() for name in supplied):
        raise _invalid("Expected nonempty names.")
    if len(set(supplied)) != len(supplied):
        raise _invalid("Duplicate contour name.")
    used = set(supplied)
    result: list[str] = []
    counts: dict[str, int] = {}
    for prefix, name in zip(kinds, explicit, strict=True):
        index = counts.get(prefix, 0) + 1
        counts[prefix] = index
        if name is None:
            candidate = f"{prefix}{index}"
            while candidate in used:
                index += 1
                candidate = f"{prefix}{index}"
            name = candidate
            used.add(name)
        result.append(name)
    return tuple(result)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
