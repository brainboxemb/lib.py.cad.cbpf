"""Plan standalone sketch-derived features using existing family translators."""

from collections.abc import Callable
from dataclasses import replace

from cbpf.backend.solidcraft.commands import MoveCommand
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.loft import translate_loft
from cbpf.backend.solidcraft.translators.plan import PlanContext, PlannedCommand
from cbpf.backend.solidcraft.translators.revolve import translate_revolve
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.shape import Face, ShapeIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError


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
        if geometry.is_unbounded or (
            isinstance(geometry.source, SketchIR)
            and isinstance(geometry.source.plane, Face)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Use a native face extrusion on its exact Boolean source.",
                "backend_translation",
            )
        extrusion = translate(geometry, f"Profile{context.next_index() + 1}")
        if extrusion.independent_text and shape.name is not None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Independent lettering cannot have a single body name.",
                "backend_translation",
            )
        step = PlannedCommand(
            replace(extrusion.command, body_name=shape.name),
            extrusion=extrusion,
            expected_name=shape.name,
        )
    result = context.emit(step)
    if position != (0, 0, 0):
        result = context.emit(PlannedCommand(MoveCommand(position, None), result))
    return result
