"""Plan standalone sketch-derived features using existing family translators."""

from collections.abc import Callable
from dataclasses import replace

from forge.backend.solidcraft.commands import MoveCommand
from forge.backend.solidcraft.translators.extrude import ExtrudePlan
from forge.backend.solidcraft.translators.loft import translate_loft
from forge.backend.solidcraft.translators.plan import PlanContext, PlannedCommand
from forge.backend.solidcraft.translators.revolve import translate_revolve
from forge.ir.extrude import ExtrudeIR
from forge.ir.loft import LoftIR
from forge.ir.revolve import RevolveIR
from forge.ir.shape import Face, ShapeIR
from forge.ir.sketch import SketchIR
from forge.shared.diagnostics import ForgeError


def plan_sketch_feature(
    shape: ShapeIR,
    geometry: ExtrudeIR | RevolveIR | LoftIR,
    position: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR, str], ExtrudePlan],
) -> int:
    """Emit the feature and one shared optional post-feature translation."""
    if isinstance(geometry, RevolveIR):
        revolution = translate_revolve(geometry)
        step = PlannedCommand(
            replace(revolution.command, body_name=shape.name),
            revolution=revolution,
            expected_name=shape.name,
        )
    elif isinstance(geometry, LoftIR):
        loft = translate_loft(geometry)
        step = PlannedCommand(
            replace(loft.command, body_name=shape.name),
            loft=loft,
            expected_name=shape.name,
        )
    else:
        if geometry.through_all or (
            isinstance(geometry.source, SketchIR)
            and isinstance(geometry.source.plane, Face)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Use a native face extrusion on its exact Boolean source.",
                "backend_translation",
            )
        extrusion = translate(geometry, f"Profile{context.next_index() + 1}")
        step = PlannedCommand(
            replace(extrusion.command, body_name=shape.name),
            extrusion=extrusion,
            expected_name=shape.name,
        )
    result = context.emit(step)
    if position != (0, 0, 0):
        result = context.emit(PlannedCommand(MoveCommand(position, None), result))
    return result
