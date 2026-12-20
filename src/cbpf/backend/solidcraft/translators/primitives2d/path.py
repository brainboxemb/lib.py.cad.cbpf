"""Native path translation: closed contours and open guides."""

from cbpf.backend.solidcraft.commands.sketch import (
    SketchArcCommand,
    SketchEntityCommand,
    SketchFilletCommand,
    SketchPolylineCommand,
    SketchTangentArcCommand,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    TangentArcSegmentIR,
)
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value
from cbpf.shared.diagnostics import ForgeError


class PathTranslator(EntityTranslator[PathIR]):
    """Translate exact closed or open paths without approximating geometry."""

    geometry_type = PathIR

    def translate(self, entity: PathIR) -> tuple[SketchEntityCommand, ...]:
        """Batch straight runs, emit exact arcs, then bind native fillets."""
        if not entity.closed:
            return _translate_open_chain(entity)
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


def _translate_open_chain(chain: PathIR) -> tuple[SketchEntityCommand, ...]:
    commands: list[SketchEntityCommand] = []
    for i, segment in enumerate(chain.segments):
        start, end = chain.vertices[i].point, chain.vertices[i + 1].point
        if isinstance(segment, TangentArcSegmentIR):
            commands.append(
                SketchTangentArcCommand(
                    chain.segments[i - 1].name,
                    (scalar_value(end[0]), scalar_value(end[1])),
                    segment.name,
                )
            )
        elif isinstance(segment, ArcThroughSegmentIR):
            commands.append(
                SketchArcCommand(
                    (native_scalar(start[0]), native_scalar(start[1])),
                    (native_scalar(end[0]), native_scalar(end[1])),
                    (
                        native_scalar(segment.through[0]),
                        native_scalar(segment.through[1]),
                    ),
                    segment.name,
                    continuation=bool(commands),
                )
            )
        else:
            points = tuple(
                (native_scalar(p[0]), native_scalar(p[1])) for p in (start, end)
            )
            commands.append(
                SketchPolylineCommand(
                    points,
                    (segment.name,),
                    closed=False,
                    continuation=bool(commands),
                    connect=True,
                )
            )
    return tuple(commands)
