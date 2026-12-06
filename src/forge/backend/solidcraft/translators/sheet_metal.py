"""Lower authored sheet creation without executing native CAD."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetHemCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
    SheetRuleCommand,
)
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.scalar import scalar_value
from forge.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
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
    intent: SheetFoldIR
    | SheetEdgeFlangeIR
    | SheetHemIR
    | SheetPathFlangeIR
    | SheetPerforateIR,
) -> tuple[
    SheetFoldCommand
    | SheetEdgeFlangeCommand
    | SheetHemCommand
    | SheetPathFlangeCommand
    | SheetPerforateCommand,
    SketchIR | None,
]:
    """Lower one receiver-preserving operation without rule mutation."""
    if isinstance(intent, SheetHemIR):
        return (
            SheetHemCommand(
                intent.edges,
                native_scalar(intent.length),
                None if intent.gap is None else native_scalar(intent.gap),
                intent.flip,
            ),
            None,
        )
    if isinstance(intent, SheetPathFlangeIR):
        chain = intent.path.open_chain
        if chain is None or not 1 <= len(chain.segments) <= 64:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Native path flange requires 1 to 64 straight lines.",
                "backend_translation",
            )
        return (
            SheetPathFlangeCommand(
                intent.edge,
                None if intent.radius is None else native_scalar(intent.radius),
            ),
            intent.path,
        )
    if isinstance(intent, SheetPerforateIR):
        diameter = scalar_value(intent.diameter)
        pitch = scalar_value(intent.pitch)
        if pitch <= diameter:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Native perforation pitch must exceed its diameter.",
                "backend_translation",
            )
        return (
            SheetPerforateCommand(
                native_scalar(intent.diameter),
                native_scalar(intent.pitch),
                (
                    diameter,
                    pitch,
                    diameter if intent.margin is None else scalar_value(intent.margin),
                ),
                None if intent.margin is None else native_scalar(intent.margin),
                intent.pattern,
            ),
            None,
        )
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
