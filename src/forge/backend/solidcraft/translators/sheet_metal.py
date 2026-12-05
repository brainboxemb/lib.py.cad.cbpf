"""Lower authored sheet creation without executing native CAD."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetRuleCommand,
)
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.scalar import scalar_value
from forge.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
)
from forge.ir.sketch import SketchIR
from forge.shared.diagnostics import ForgeError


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


def translate_sheet_continuation(
    intent: SheetFoldIR | SheetEdgeFlangeIR,
) -> tuple[SheetFoldCommand | SheetEdgeFlangeCommand, SketchIR | None]:
    """Lower one receiver-preserving operation without rule mutation."""
    angle = native_scalar(intent.angle, "deg")
    if isinstance(intent, SheetFoldIR):
        sketch = intent.line if isinstance(intent.line, SketchIR) else None
        return (
            SheetFoldCommand(
                angle,
                intent.position,
                intent.flip,
                intent.fixed,
                None if isinstance(intent.line, SketchIR) else intent.line,
            ),
            sketch,
        )
    if scalar_value(intent.angle) < 0:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Native edge flange requires a positive angle; signed parity is unqualified.",
            "backend_translation",
        )
    return (
        SheetEdgeFlangeCommand(
            intent.edges,
            native_scalar(intent.height),
            angle,
            intent.height_from,
            intent.position,
            intent.flip,
        ),
        None,
    )
