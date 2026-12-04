"""Point-based closed contour authoring."""

from collections.abc import Sequence

from forge.frontend.parameters import Expression, Scalar, dimension_value
from forge.frontend.primitives2d.contour import Contour2D, allocate_names
from forge.ir.scalar import ScalarIR
from forge.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR
from forge.shared.diagnostics import ForgeError

Point = tuple[float | ScalarIR, float | ScalarIR]


class Polygon2D(Contour2D):
    """Create a closed contour from ordered local XY vertices."""

    def __init__(
        self,
        points: Sequence[
            tuple[Scalar, Scalar]
            | tuple[Scalar, Scalar, Scalar]
            | tuple[str, tuple[Scalar, Scalar] | tuple[Scalar, Scalar, Scalar]]
        ],
    ) -> None:
        """Create a closed polygon.

        Args:
            points: Named or unnamed vertices; names also label outgoing edges.
        """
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
        vertices = allocate_names(("vertex",) * len(rows), vertex_labels)
        segments = allocate_names(("line",) * len(rows), vertex_labels)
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


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
