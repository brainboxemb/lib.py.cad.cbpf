"""Lower authored sheet creation without executing native CAD."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.sheet_metal import (
    SheetFlangeCommand,
    SheetRuleCommand,
)
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.scalar import scalar_value
from forge.ir.sheet_metal import SheetBaseIR, SheetContourFlangeIR
from forge.ir.sketch import SketchIR


@dataclass(frozen=True)
class SheetPlan:
    """One explicit native rule, sketch dependency and independent sheet."""

    rule: SheetRuleCommand
    sketch: SketchIR
    command: SheetFlangeCommand


def translate_sheet_creation(
    intent: SheetBaseIR | SheetContourFlangeIR, name: str | None = None
) -> SheetPlan:
    """Keep scalar expressions and the exact sketch and rule identities."""
    rule = intent.rule
    if isinstance(intent, SheetContourFlangeIR):
        sketch = intent.contour
        command = SheetFlangeCommand(
            rule.name,
            name,
            distance=native_scalar(intent.distance),
            flip=intent.flip,
            reverse=intent.reverse,
        )
    else:
        sketch = intent.blank
        command = SheetFlangeCommand(rule.name, name)
    return SheetPlan(
        SheetRuleCommand(
            rule.name,
            native_scalar(rule.thickness),
            native_scalar(rule.bend_radius),
            native_scalar(rule.k_factor, ""),
            (
                scalar_value(rule.thickness),
                scalar_value(rule.bend_radius),
                scalar_value(rule.k_factor),
            ),
        ),
        sketch,
        command,
    )
