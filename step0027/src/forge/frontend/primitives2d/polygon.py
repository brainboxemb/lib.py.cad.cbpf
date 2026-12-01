"""Point-based closed contour authoring."""

from collections.abc import Sequence

from forge.frontend.primitives2d.contour import Contour2D
from forge.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR
from forge.shared.diagnostics import ForgeError


class Polygon2D(Contour2D):
    """Create a closed contour from ordered local XY vertices."""

    def __init__(
        self,
        points: Sequence[
            tuple[float, float]
            | tuple[float, float, float]
            | tuple[str, tuple[float, float] | tuple[float, float, float]]
        ],
    ) -> None:
        """Create a closed polygon.

        Args:
            points: Named or unnamed vertices; names also label outgoing edges.
        """
        rows = tuple(points)
        vertex_labels: list[str | None] = []
        coordinates: list[tuple[tuple[float, float], float | None]] = []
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
        vertices = allocate_names("vertex", vertex_labels)
        segments = allocate_names("line", vertex_labels)
        super().__init__(
            ContourIR(
                tuple(
                    ContourVertexIR(point, label, radius)
                    for (point, radius), label in zip(
                        coordinates, vertices, strict=True
                    )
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


def _point(value: object) -> tuple[tuple[float, float], float | None]:
    if not isinstance(value, (tuple, list)) or len(value) not in (2, 3):
        raise _invalid("Expected an XY or XY-radius vertex.")
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in value):
        raise _invalid("Expected numeric coordinates and radius.")
    return (float(value[0]), float(value[1])), float(value[2]) if len(
        value
    ) == 3 else None


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
