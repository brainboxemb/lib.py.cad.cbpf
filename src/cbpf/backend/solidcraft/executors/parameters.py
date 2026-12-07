"""Execute native parameter declarations and edits."""

from __future__ import annotations

import math

from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.translators.parameters import (
    translate_parameter_edit,
    translate_parameters,
)
from cbpf.ir.model import ModelIR
from cbpf.shared.diagnostics import ForgeError


class ParameterExecutor:
    """Declare and edit native parameters with exact value validation."""

    def __init__(self, context: ExecutionContext) -> None:
        """Bind the active execution context for parameter operations."""
        self._context = context

    def declare(self, model: ModelIR) -> None:
        """Declare validated model parameters in native dependency order."""
        commands = translate_parameters(model.parameters)
        session = self._context.session
        for command in commands:
            self._context.record(command)
            observed = native_payload(session.call("execute", command.to_dict()))
            value = observed.get("value")
            if (
                observed.get("name") != command.name
                or observed.get("unit") != command.unit
                or isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isclose(value, command.expected_value, abs_tol=1e-8)
            ):
                raise invalid_response("Native parameter differs from authored intent.")

    def apply_edits(self, model: ModelIR) -> None:
        """Apply validated final edits; a failed rebuild invalidates this session."""
        if not model.parameter_edits:
            return
        try:
            session = self._context.session
            for edit, expected in zip(
                model.parameter_edits, model.parameter_edit_values, strict=True
            ):
                command = translate_parameter_edit(edit, model.parameters)
                self._context.record(command)
                observed = native_payload(session.call("execute", command.to_dict()))
                changed = observed.get("changed")
                if (
                    observed.get("errors") != []
                    or not isinstance(changed, dict)
                    or set(changed) != {name for name, _ in expected}
                    or any(
                        type(changed[name]) not in (int, float)
                        or not math.isclose(
                            changed[name], value, rel_tol=1e-8, abs_tol=1e-8
                        )
                        for name, value in expected
                    )
                ):
                    raise ForgeError(
                        "BACKEND_PARAMETER_EDIT_FAILED",
                        f"Native parameter edit failed: {observed!r}.",
                        "backend_execution",
                    )
        except Exception:
            self._context.parameter_edit_failed = True
            raise
