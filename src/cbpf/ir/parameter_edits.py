"""Ordered, backend-neutral edits after valid native construction."""

from dataclasses import dataclass, replace

from cbpf.ir.parameter import ParameterIR, unit_role
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import BinaryIR, FunctionIR, LiteralIR, NegateIR, ScalarIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ParameterEditIR:
    """One atomic batch of changes to existing model parameters."""

    changes: tuple[tuple[str, ScalarIR], ...]

    def __post_init__(self) -> None:
        """Reject empty, duplicate or untyped edit requests."""
        names = [name for name, _ in self.changes]
        if (
            not names
            or len(set(names)) != len(names)
            or not all(name.isidentifier() for name in names)
            or not all(isinstance(value, ScalarIR) for _, value in self.changes)
        ):
            raise invalid_edit("Expected unique named scalar changes.")

    def to_dict(self) -> dict[str, object]:
        """Retain the expressions, not just their evaluated values."""
        return {"changes": {name: value.to_dict() for name, value in self.changes}}


def resolve_parameter_edits(
    objects: object, edits: tuple[ParameterEditIR, ...]
) -> tuple[tuple[ParameterIR, ...], tuple[tuple[tuple[str, float], ...], ...]]:
    """Resolve extra dependencies and prove the final expression graph per batch."""
    parameters = resolve_parameters(objects)
    extra: list[tuple[ScalarIR, str]] = []
    expressions = {parameter.name: parameter.expression for parameter in parameters}
    expectations = []
    for edit in edits:
        if not isinstance(edit, ParameterEditIR):
            raise invalid_edit("Expected typed parameter edits.")
        by_name = {parameter.name: parameter for parameter in parameters}
        for name, value in edit.changes:
            parameter = by_name.get(name)
            if parameter is None or not isinstance(expressions[name], LiteralIR):
                raise invalid_edit(f"Not an editable model input: {name}.")
            assert parameter.unit is not None
            extra.append((value, unit_role(parameter.unit)))
        parameters = resolve_parameters(objects, extra_scalars=tuple(extra))
        for parameter in parameters:
            expressions.setdefault(parameter.name, parameter.expression)
        expressions.update(edit.changes)
        values = _evaluate_parameters(parameters, expressions)
        expectations.append(tuple((name, values[name]) for name, _ in edit.changes))
    return parameters, tuple(expectations)


def parameter_references(value: ScalarIR) -> tuple[ParameterIR, ...]:
    """Collect actual named identities, including dependencies of declarations."""
    if isinstance(value, ParameterIR):
        return (value, *parameter_references(value.expression))
    if isinstance(value, BinaryIR):
        return (*parameter_references(value.left), *parameter_references(value.right))
    if isinstance(value, FunctionIR):
        return tuple(
            item for arg in value.arguments for item in parameter_references(arg)
        )
    if isinstance(value, NegateIR):
        return parameter_references(value.operand)
    return ()


def invalid_edit(message: str) -> ForgeError:
    """Return a structured model-definition diagnostic."""
    return ForgeError("INVALID_PARAMETER_EDIT", message, "model_definition")


def _evaluate_parameters(
    parameters: tuple[ParameterIR, ...], expressions: dict[str, ScalarIR]
) -> dict[str, float]:
    by_name = {parameter.name: parameter for parameter in parameters}
    resolved: dict[str, ParameterIR] = {}
    active: set[str] = set()

    def parameter(name: str) -> ParameterIR:
        if name in active:
            raise invalid_edit(f"Cyclic parameter edit: {name}.")
        if name not in resolved:
            active.add(name)
            resolved[name] = replace(
                by_name[name], expression=expression(expressions[name])
            )
            active.remove(name)
        return resolved[name]

    def expression(value: ScalarIR) -> ScalarIR:
        if isinstance(value, ParameterIR):
            return parameter(value.name)
        if isinstance(value, BinaryIR):
            return replace(
                value, left=expression(value.left), right=expression(value.right)
            )
        if isinstance(value, FunctionIR):
            return replace(
                value, arguments=tuple(expression(arg) for arg in value.arguments)
            )
        if isinstance(value, NegateIR):
            return replace(value, operand=expression(value.operand))
        return value

    return {name: parameter(name).evaluate() for name in by_name}
