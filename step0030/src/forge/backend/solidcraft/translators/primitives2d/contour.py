"""Native contour translation: batched lines, exact arcs and fillets."""

from forge.backend.solidcraft.commands.sketch import (
    SketchArcCommand,
    SketchEntityCommand,
    SketchFilletCommand,
    SketchPolylineCommand,
)
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.scalar import ScalarIR, add_scalar
from forge.ir.sketch import ArcThroughSegmentIR, ContourIR, LineSegmentIR
from forge.shared.diagnostics import ForgeError


class ContourTranslator(EntityTranslator[ContourIR]):
    """Translate a closed contour without approximating its geometry."""

    geometry_type = ContourIR

    def translate(self, entity: ContourIR) -> tuple[SketchEntityCommand, ...]:
        """Batch straight runs, emit exact arcs, then bind native fillets."""
        if len(entity.vertices) > 10000:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "SolidCraft contour supports at most 10000 vertices.",
                "backend_translation",
            )
        dx, dy = entity.position
        points = tuple(_point(v.point, dx, dy) for v in entity.vertices)
        preserve = any(isinstance(v.radius, ScalarIR) for v in entity.vertices)
        draws: list[SketchEntityCommand] = []
        if all(isinstance(s, LineSegmentIR) for s in entity.segments):
            draws.append(
                SketchPolylineCommand(
                    points,
                    tuple(s.name for s in entity.segments),
                    preserve_vertices=preserve,
                )
            )
        else:
            i = 0
            count = len(points)
            while i < count:
                segment = entity.segments[i]
                if isinstance(segment, ArcThroughSegmentIR):
                    draws.append(
                        SketchArcCommand(
                            points[i],
                            points[(i + 1) % count],
                            _point(segment.through, dx, dy),
                            segment.name,
                            continuation=bool(draws),
                        )
                    )
                    i += 1
                else:
                    first = i
                    while i < count and isinstance(entity.segments[i], LineSegmentIR):
                        i += 1
                    draws.append(
                        SketchPolylineCommand(
                            tuple(points[j % count] for j in range(first, i + 1)),
                            tuple(s.name for s in entity.segments[first:i]),
                            closed=False,
                            continuation=bool(draws),
                            preserve_vertices=preserve,
                        )
                    )
        fillets = tuple(
            SketchFilletCommand(
                entity.segments[i - 1].name,
                entity.segments[i].name,
                f"fillet_{vertex.name}",
                native_scalar(vertex.radius),
            )
            for i, vertex in enumerate(entity.vertices)
            if vertex.radius is not None
        )
        return (*draws, *fillets)


def _point(
    point: tuple[float | ScalarIR, float | ScalarIR],
    dx: float | ScalarIR,
    dy: float | ScalarIR,
) -> tuple[float | str, float | str]:
    return (
        native_scalar(add_scalar(point[0], dx)),
        native_scalar(add_scalar(point[1], dy)),
    )
