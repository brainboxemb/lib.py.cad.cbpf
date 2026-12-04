"""Translate neutral native revolve intent without a planar kernel."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.revolve import RevolveCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.revolve import RevolveIR
from forge.ir.sketch import SketchIR


@dataclass(frozen=True)
class RevolvePlan:
    """One exact sketch dependency and one native revolve."""

    sketch: SketchIR
    command: RevolveCommand


def translate_revolve(intent: RevolveIR) -> RevolvePlan:
    """Retain owner-local axis expressions and native angle units."""
    return RevolvePlan(
        intent.source,
        RevolveCommand(
            tuple(native_scalar(value) for value in intent.axis.origin),
            intent.axis.direction,
            native_scalar(intent.angle, "deg"),
            intent.sym,
        ),
    )
