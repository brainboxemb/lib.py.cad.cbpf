"""Resolve scalar declaration units and dependencies at typed use sites."""

from collections.abc import Iterable
from dataclasses import fields, is_dataclass

from cbpf.ir.parameter import DimensionedLiteralIR, ParameterIR, unit_role
from cbpf.ir.scalar import BinaryIR, FunctionIR, LiteralIR, NegateIR, ScalarIR
from cbpf.shared.diagnostics import ForgeError


def resolve_parameters(
    objects: object,
    *,
    sources: dict[str, ParameterIR] | None = None,
    extra_scalars: tuple[tuple[ScalarIR, str], ...] = (),
) -> tuple[ParameterIR, ...]:
    """Return geometry-reachable declarations, dependencies before consumers.

    Primitive, planar dimension and extrusion extent fields are lengths.
    Other roles are declared by the owning dataclass field.
    """
    definitions: dict[str, ParameterIR] = {}
    resolved: dict[str, ParameterIR] = {}
    active: set[str] = set()

    def visit(value: ScalarIR, unit: str) -> None:
        if isinstance(value, ParameterIR):
            previous = definitions.get(value.name)
            if previous is not None and previous is not value:
                raise ForgeError(
                    "PARAMETER_NAME_CONFLICT", value.name, "model_definition"
                )
            definitions[value.name] = value
            if value.unit is not None and unit_role(value.unit) != unit:
                raise _unit_error(value.name, unit, value.unit)
            if value.name in active:
                raise ForgeError("PARAMETER_CYCLE", value.name, "model_definition")
            if value.name in resolved:
                existing_unit = resolved[value.name].unit
                assert existing_unit is not None
                if unit_role(existing_unit) != unit:
                    raise _unit_error(value.name, unit, resolved[value.name].unit)
                return
            active.add(value.name)
            visit(value.expression, unit)
            active.remove(value.name)
            resolved[value.name] = ParameterIR(
                value.name, value.expression, unit if value.unit is None else value.unit
            )
        elif isinstance(value, DimensionedLiteralIR):
            if unit_role(value.unit) != unit:
                raise _unit_error("dimensioned literal", unit, value.unit)
        elif isinstance(value, BinaryIR):
            left, right = operand_units(value, unit)
            visit(value.left, left)
            visit(value.right, right)
        elif isinstance(value, FunctionIR):
            roles = function_units(value, unit)
            for argument, role in zip(value.arguments, roles, strict=True):
                visit(argument, role)
        elif isinstance(value, NegateIR):
            visit(value.operand, unit)
        elif not isinstance(value, LiteralIR):
            raise ForgeError(
                "UNSUPPORTED_SCALAR", type(value).__name__, "model_definition"
            )

    for scalar, unit in _geometry_scalars(objects, set(), set()):
        visit(scalar, unit)
    for scalar, unit in extra_scalars:
        visit(scalar, unit)
    if sources is not None:
        sources.update(definitions)
    return tuple(resolved.values())


def operand_units(value: BinaryIR, unit: str) -> tuple[str, str]:
    """Determine operand dimensions for the supported elementary arithmetic."""
    if value.operand_roles is not None:
        if unit != "mm":
            raise ForgeError(
                "PARAMETER_UNIT_MISMATCH",
                "Derived length product requires a length result.",
                "model_definition",
            )
        return value.operand_roles
    if value.operator in ("+", "-"):
        return unit, unit
    if value.operator == "/":
        left, right = _unit_hint(value.left), _unit_hint(value.right)
        if unit == "":
            # A required ratio may give a plain Python number the known
            # operand's canonical unit. A length result still means scaling.
            if (
                left is not None
                and left in ("mm", "deg")
                and (left == right or isinstance(value.right, LiteralIR))
            ):
                return left, left
            if (
                right is not None
                and right in ("mm", "deg")
                and isinstance(value.left, LiteralIR)
            ):
                return right, right
        return unit, ""
    if unit == "":
        return "", ""
    left, right = _unit_hint(value.left), _unit_hint(value.right)
    if right == "" and left != "":
        return unit, ""
    if left == "" and right != "":
        return "", unit
    if left is None and (isinstance(value.left, LiteralIR) or right == unit):
        return "", unit
    if right is None and (isinstance(value.right, LiteralIR) or left == unit):
        return unit, ""
    if left == right == unit:
        left_ratio = _contextual_ratio(value.left, unit)
        right_ratio = _contextual_ratio(value.right, unit)
        if left_ratio != right_ratio:
            return ("", unit) if left_ratio else (unit, "")
    raise ForgeError(
        "AMBIGUOUS_PARAMETER_UNIT",
        "Multiplication needs one explicit unitless factor or a numeric literal.",
        "model_definition",
    )


def function_units(value: FunctionIR, unit: str) -> tuple[str, ...]:
    """Resolve the supported function dimensional contracts."""
    if value.name in ("sin", "cos"):
        if unit != "":
            raise ForgeError(
                "SCALAR_FUNCTION_UNIT",
                "Expected unitless trig result.",
                "model_definition",
            )
        return ("deg",)
    if value.name in ("sqrt", "atan"):
        expected = "deg" if value.name == "atan" else ""
        if unit != expected:
            raise ForgeError(
                "SCALAR_FUNCTION_UNIT",
                f"{value.name} returns {expected or 'a unitless value'}, not {unit}.",
                "model_definition",
            )
        return ("",)
    if value.name in ("round", "floor") and unit != "":
        raise ForgeError(
            "SCALAR_FUNCTION_UNIT",
            f"{value.name} currently requires a unitless value.",
            "model_definition",
        )
    return (unit,) * len(value.arguments)


def _geometry_scalars(
    value: object,
    seen: set[tuple[int, str]],
    active: set[int],
    unit: str = "mm",
) -> Iterable[tuple[ScalarIR, str]]:
    if isinstance(value, ScalarIR):
        yield value, unit
        return
    if not isinstance(value, tuple) and (
        not is_dataclass(value) or isinstance(value, type)
    ):
        return
    identity = id(value)
    key = (identity, unit)
    if identity in active:
        raise ForgeError(
            "PARAMETER_CYCLE", "Cyclic geometry fields.", "model_definition"
        )
    if key in seen:
        return
    seen.add(key)
    active.add(identity)
    try:
        if isinstance(value, tuple):
            for item in value:
                yield from _geometry_scalars(item, seen, active, unit)
        else:
            for field in fields(value):
                role = field.metadata.get("unit_role", unit)
                if role not in ("mm", "deg", ""):
                    raise ForgeError(
                        "INVALID_PARAMETER_UNIT",
                        f"Invalid unit role for {field.name}: {role!r}.",
                        "model_definition",
                    )
                yield from _geometry_scalars(
                    getattr(value, field.name), seen, active, role
                )
    finally:
        active.remove(identity)


def _unit_hint(value: ScalarIR) -> str | None:
    if isinstance(value, DimensionedLiteralIR):
        return unit_role(value.unit)
    if isinstance(value, ParameterIR):
        return (
            unit_role(value.unit)
            if value.unit is not None
            else _unit_hint(value.expression)
        )
    if isinstance(value, FunctionIR):
        if value.name == "atan":
            return "deg"
        if value.name in ("sqrt", "round", "floor", "sin", "cos"):
            return ""
        return next(
            (hint for arg in value.arguments if (hint := _unit_hint(arg)) is not None),
            None,
        )
    if isinstance(value, NegateIR):
        return _unit_hint(value.operand)
    if isinstance(value, BinaryIR):
        if value.operand_roles is not None:
            return "mm"
        left, right = _unit_hint(value.left), _unit_hint(value.right)
        if value.operator in ("+", "-"):
            return left if left is not None else right
        if value.operator == "/":
            if left == right and left in ("mm", "deg"):
                return ""
            return left
        if left == "" or isinstance(value.left, LiteralIR):
            return right
        if right == "" or isinstance(value.right, LiteralIR):
            return left
    return None


def _contextual_ratio(value: ScalarIR, unit: str) -> bool:
    # Preserve the ordinary scaling default unless multiplication by a
    # dimensioned operand specifically requires the quotient to be a ratio.
    return (
        isinstance(value, BinaryIR)
        and value.operator == "/"
        and isinstance(value.right, LiteralIR)
        and _unit_hint(value.left) == unit
    )


def _unit_error(name: str, expected: str, actual: str | None) -> ForgeError:
    return ForgeError(
        "PARAMETER_UNIT_MISMATCH",
        f"Parameter {name!r} requires {expected!r}, but has {actual!r}.",
        "model_definition",
    )
