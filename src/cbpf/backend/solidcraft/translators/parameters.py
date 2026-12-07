"""Render neutral expressions only at the SolidCraft translation boundary."""

from cbpf.backend.solidcraft.commands.parameters import (
    AddParameterCommand,
    ChangeParametersCommand,
)
from cbpf.ir.parameter import DimensionedLiteralIR, ParameterIR, unit_role
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.parameter_units import function_units, operand_units
from cbpf.ir.scalar import (
    BinaryIR,
    FunctionIR,
    LiteralIR,
    NegateIR,
    ScalarIR,
    add_scalar,
    scale_scalar,
)
from cbpf.shared.diagnostics import ForgeError


def translate_parameters(
    parameters: tuple[ParameterIR, ...],
) -> tuple[AddParameterCommand, ...]:
    """Lower declarations in dependency order, preserving authored names."""
    commands = []
    for item in parameters:
        if item.unit is None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_PARAMETER_UNIT",
                "Resolve parameter units before native translation.",
                "backend_translation",
            )
        unit = item.unit
        if isinstance(item.expression, LiteralIR) and unit_role(unit) != unit:
            expression: float | str = f"{_number(item.expression.value)} {unit}"
        else:
            expression = native_scalar(item.expression, unit_role(unit))
        commands.append(
            AddParameterCommand(item.name, expression, unit, item.evaluate())
        )
    return tuple(commands)


def translate_parameter_edit(
    edit: ParameterEditIR, parameters: tuple[ParameterIR, ...]
) -> ChangeParametersCommand:
    """Preserve native input identity and the declared unit of a numeric edit."""
    units = {parameter.name: parameter.unit or "" for parameter in parameters}
    return ChangeParametersCommand(
        tuple(
            (
                name,
                f"{_number(value.value)} {units[name]}".rstrip()
                if isinstance(value, LiteralIR)
                else _expression(value, unit_role(units[name])),
            )
            for name, value in edit.changes
        )
    )


def native_scalar(value: float | ScalarIR, unit: str = "mm") -> float | str:
    """Preserve scalar dependencies in a native command field."""
    if isinstance(value, LiteralIR):
        return value.value
    if isinstance(value, ScalarIR):
        return _expression(value, unit)
    return value


def half_offset(position: float | ScalarIR, size: float | ScalarIR) -> float | str:
    """Retain an associative half-size offset from a literal position."""
    if isinstance(position, ScalarIR):
        offset = (
            f"({_expression(size, 'mm')}) / 2"
            if isinstance(size, ScalarIR)
            else f"{_number(size / 2)} mm"
        )
        return f"({_expression(position, 'mm')} + {offset})"
    if isinstance(size, ScalarIR):
        return f"({_number(position)} mm + ({_expression(size, 'mm')}) / 2)"
    return position + size / 2


def cylinder_base(
    position: float | ScalarIR, height: float | ScalarIR, direction: float
) -> float | str:
    """Keep the centered cylinder's base associative with its height."""
    if isinstance(position, ScalarIR):
        return native_scalar(add_scalar(position, scale_scalar(height, -direction / 2)))
    if isinstance(height, ScalarIR):
        if direction == 0:
            return position
        return (
            f"({_number(position)} mm - ({_expression(height, 'mm')}) "
            f"* {_number(direction / 2)})"
        )
    return position - height / 2 * direction


def _expression(value: ScalarIR, unit: str) -> str:
    if isinstance(value, DimensionedLiteralIR):
        return f"{_number(value.value)} {value.unit}".rstrip()
    if isinstance(value, LiteralIR):
        return f"{_number(value.value)} {unit}".rstrip()
    if isinstance(value, ParameterIR):
        return value.name
    if isinstance(value, FunctionIR):
        roles = function_units(value, unit)
        arguments = ", ".join(
            _expression(arg, role)
            for arg, role in zip(value.arguments, roles, strict=True)
        )
        return f"{value.name}({arguments})"
    if isinstance(value, NegateIR):
        return f"(-{_expression(value.operand, unit)})"
    if isinstance(value, BinaryIR):
        left, right = operand_units(value, unit)
        return (
            f"({_expression(value.left, left)} {value.operator} "
            f"{_expression(value.right, right)})"
        )
    raise ForgeError(
        "BACKEND_UNSUPPORTED_SCALAR", type(value).__name__, "backend_translation"
    )


def _number(value: float) -> str:
    number = float(value)
    return str(int(number)) if number.is_integer() else repr(number)
