"""Execute native sheet rule, sketch and manufacturing evidence operations."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from cbpf.backend.solidcraft.commands import Command
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
)
from cbpf.backend.solidcraft.configuration import record_suppressed_extrusion
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    allocate_component_sheet_rule,
    validate_new_sheet_rule,
    validate_sheet_perforation,
    validate_sheet_rule,
)
from cbpf.backend.solidcraft.translators.sheet_metal import SheetPlan
from cbpf.ir.sketch import SketchIR


class SheetMetalExecutor:
    """Bind exact rule and sketch identities and verify sheet-specific effects."""

    def __init__(self, context: ExecutionContext, sketches: SketchExecutor) -> None:
        """Bind the native context and dependent sketch executor."""
        self._context = context
        self._sketches = sketches

    def bind_base(
        self,
        plan: SheetPlan,
        command: Command,
        native_owner: int | None,
        named_bindings: dict[str, str] | None = None,
    ) -> tuple[SheetFlangeCommand, int]:
        """Create the explicit rule and finished profile before sheet creation."""
        if not isinstance(command, SheetFlangeCommand):
            raise invalid_response("Expected a sheet flange command.")
        rule = plan.rule
        existing = native_payload(
            self._context.session.call(
                "execute", {"command": "sheet.rules", "params": {}}
            )
        )
        if native_owner is not None:
            rule = allocate_component_sheet_rule(rule, existing, native_owner)
            command = replace(command, rule=rule.name)
        validate_new_sheet_rule(rule, existing)
        response = self._context.execute(rule)
        validate_sheet_rule(rule, response)
        chain = plan.sketch.open_chain
        sketch_id, boundaries, _, _ = self._sketches.create(
            plan.sketch,
            named_bindings=named_bindings,
            require_single_profile=chain is None,
        )
        sheet_curves: tuple[str, ...] = ()
        if chain is not None:
            if len(boundaries) != 1 or len(boundaries[0]) != len(chain.segments):
                raise invalid_response("Invalid observed open chain.")
            sheet_curves = boundaries[0]
        return command.bind_sketch(sketch_id, sheet_curves), sketch_id

    def bind_continuation(
        self, sketch: SketchIR, command: Command, target: str | None
    ) -> tuple[SheetFoldCommand | SheetPathFlangeCommand, int]:
        """Bind one observed open chain to its exact continuing sheet receiver."""
        if (
            not isinstance(command, (SheetFoldCommand, SheetPathFlangeCommand))
            or target is None
            or sketch.open_chain is None
        ):
            raise invalid_response("Expected one observed sheet continuation.")
        sketch_id, boundaries, _, _ = self._sketches.create(sketch)
        if len(boundaries) != 1 or len(boundaries[0]) != len(
            sketch.open_chain.segments
        ):
            raise invalid_response("Invalid observed sheet continuation curves.")
        if isinstance(command, SheetFoldCommand):
            if len(boundaries[0]) != 1:
                raise invalid_response("Expected one observed straight fold curve.")
            return command.bind_sketch(sketch_id, boundaries[0][0]), sketch_id
        return command.bind_sketch(sketch_id, boundaries[0]), sketch_id

    def observe_flat_pattern(self, target: str | None) -> dict[str, Any]:
        """Observe the native flat-pattern metadata without changing the sheet."""
        if target is None:
            raise invalid_response("Missing perforation target.")
        return native_payload(
            self._context.session.call(
                "execute",
                {
                    "command": "sheet.flat_pattern",
                    "params": {"body": target, "summary": True},
                },
            )
        )

    def verify_perforation(
        self,
        command: SheetPerforateCommand,
        feature: int | None,
        before: dict[str, Any] | None,
        target: str | None,
    ) -> None:
        """Require one exact new manufacturing field on the retained receiver."""
        if before is None or feature is None:
            raise invalid_response("Missing perforation transition evidence.")
        after = self.observe_flat_pattern(target)
        validate_sheet_perforation(command, feature, before, after)

    def execute_suppressed(
        self, command: Command, sheet_receiver: bool
    ) -> tuple[dict[str, Any], ValidatedTransition]:
        """Record one initially suppressed optional cut with independent proof."""
        if not sheet_receiver or not isinstance(command, ExtrudeCommand):
            raise invalid_response("Expected an optional direct sheet cut.")
        name = self._context.physical_feature_name(
            f"CBPF Optional Cut {command.sketch}"
        )
        return record_suppressed_extrusion(
            command, name, self._context.execute, self._context.measure
        )
