"""Point-based closed contour authoring."""

from collections.abc import Sequence

from forge.frontend.primitives2d.contour import Contour2D
from forge.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR
from forge.shared.diagnostics import ForgeError

class Polygon2D(Contour2D):
    """Create a closed contour from ordered local XY vertices."""

    def __init__(
        self,
        points: Sequence[tuple[float, float] | tuple[str, tuple[float, float]]],
        *,
        names: Sequence[str | None] | None = None,
    ) -> None:
        """Create a closed polygon.

        Args:
            points: Ordered XY vertices or named (name, (x, y)) vertices.
            names: Optional names for outgoing segments; None entries are auto.
        """
        rows = tuple(points)
        named = tuple(
            isinstance(row, (tuple, list))
            and len(row) == 2
            and isinstance(row[0], str)
            for row in rows
        )
        if any(named):
            if not all(named) or names is not None:
                raise _invalid("Do not mix named vertices and other naming forms.")
        vertex_labels: list[str | None] = []
        coordinates: list[tuple[float, float]] = []
        for row in rows:
            if not isinstance(row, (tuple, list)) or len(row) != 2:
                raise _invalid("Expected an XY vertex.")
            if isinstance(row[0], str):
                vertex_labels.append(row[0])
                coordinates.append(_point(row[1]))
            else:
                vertex_labels.append(None)
                coordinates.append(_point(row))
        segment_labels = tuple(names) if names is not None else tuple(vertex_labels)
        if isinstance(names, str) or len(segment_labels) != len(rows):
            raise _invalid("Expected one name per edge.")
        vertices = allocate_names("vertex", vertex_labels)
        segments = allocate_names("line", segment_labels)
        super().__init__(
            ContourIR(
                tuple(
                    ContourVertexIR(point, label)
                    for point, label in zip(coordinates, vertices, strict=True)
                ),
                tuple(LineSegmentIR(label) for label in segments),
            )
        )


def allocate_names(prefix: str, explicit: Sequence[str | None]) -> tuple[str, ...]:
    """Allocate deterministic names, reserving explicit names in advance."""
    supplied = [name for name in explicit if name is not None]
    if any(not isinstance(name, str) or not name.strip() for name in supplied):
        raise _invalid("Expected nonempty names.")
    if len(set(supplied)) != len(supplied):
        raise _invalid("Duplicate contour name.")
    used = set(supplied)
    result: list[str] = []
    for index, name in enumerate(explicit, 1):
        if name is None:
            candidate = f"{prefix}{index}"
            while candidate in used:
                index += 1
                candidate = f"{prefix}{index}"
            name = candidate
            used.add(name)
        result.append(name)
    return tuple(result)


def _point(value: object) -> tuple[float, float]:
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise _invalid("Expected an XY vertex.")
    x, y = value
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (x, y)):
        raise _invalid("Expected numeric coordinates.")
    return float(x), float(y)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
