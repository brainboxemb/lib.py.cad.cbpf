"""Lower neutral ordered loft sections to one native command plan."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.loft import LoftCommand
from forge.ir.loft import LoftIR
from forge.ir.sketch import SketchIR


@dataclass(frozen=True)
class LoftPlan:
    """Two ordered sketch dependencies and one native solid command."""

    sections: tuple[SketchIR, SketchIR]
    command: LoftCommand


def translate_loft(intent: LoftIR) -> LoftPlan:
    """Preserve both immutable sections without sampling geometry."""
    return LoftPlan(intent.sections, LoftCommand())
