"""Native closed polyline translation."""

from forge.backend.solidcraft.commands.sketch import (
    SketchEntityCommand,
    SketchFilletCommand,
    SketchPolylineCommand,
)
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.sketch import ContourIR
from forge.shared.diagnostics import ForgeError


class ContourTranslator(EntityTranslator[ContourIR]):
    """Translate a closed contour in one native draw command."""

    geometry_type = ContourIR

    def translate(self, entity: ContourIR) -> tuple[SketchEntityCommand, ...]:
        """Preserve ordered edges and semantic names."""
        if len(entity.vertices) > 10000:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "SolidCraft polyline supports at most 10000 points.",
                "backend_translation",
            )
        dx, dy = entity.position
        draw = SketchPolylineCommand(
            tuple((v.point[0] + dx, v.point[1] + dy) for v in entity.vertices),
            tuple(s.name for s in entity.segments),
        )
        fillets = tuple(
            SketchFilletCommand(
                entity.segments[i - 1].name,
                entity.segments[i].name,
                f"fillet_{vertex.name}",
                vertex.radius,
            )
            for i, vertex in enumerate(entity.vertices)
            if vertex.radius is not None
        )
        return (draw, *fillets)
