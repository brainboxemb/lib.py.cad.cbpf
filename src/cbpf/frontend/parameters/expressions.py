"""Public symbolic scalar values and arithmetic helpers."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from enum import Enum
from typing import Literal, TypeAlias

from cbpf.ir.parameter import DimensionedLiteralIR, ParameterIR, unit_from_name
from cbpf.ir.scalar import (
    BinaryIR,
    FunctionIR,
    LiteralIR,
    NegateIR,
    ScalarIR,
    scale_scalar,
)
from cbpf.shared.diagnostics import ForgeError, invalid_dimension


@dataclass(frozen=True, eq=False)
class Expression:
    """A symbolic value that retains its backend-neutral expression."""

    ir: ScalarIR

    def __add__(self, other: Scalar) -> Expression:
        """Add a scalar without evaluating it."""
        return self._binary("+", other)

    def __radd__(self, other: Scalar) -> Expression:
        """Add this expression to a left operand."""
        return self._binary("+", other, reverse=True)

    def __sub__(self, other: Scalar) -> Expression:
        """Subtract a scalar symbolically."""
        return self._binary("-", other)

    def __rsub__(self, other: Scalar) -> Expression:
        """Subtract this expression from a left operand."""
        return self._binary("-", other, reverse=True)

    def __mul__(self, other: Scalar) -> Expression:
        """Multiply by a scalar symbolically."""
        return self._binary("*", other)

    def __rmul__(self, other: Scalar) -> Expression:
        """Multiply a left operand by this expression."""
        return self._binary("*", other, reverse=True)

    def __truediv__(self, other: Scalar) -> Expression:
        """Divide by a scalar symbolically."""
        return self._binary("/", other)

    def __rtruediv__(self, other: Scalar) -> Expression:
        """Divide a left operand by this expression."""
        return self._binary("/", other, reverse=True)

    def __neg__(self) -> Expression:
        """Negate the symbolic value."""
        return Expression(NegateIR(self.ir))

    def __pos__(self) -> Expression:
        """Retain this symbolic value."""
        return self

    def __eq__(self, other: object) -> bool:
        """Reject implicit comparison of a symbolic expression."""
        raise ForgeError(
            "SYMBOLIC_PYTHON_VALUE",
            "Use num() for Python comparisons.",
            "model_definition",
        )

    def __ne__(self, other: object) -> bool:
        """Reject implicit comparison of a symbolic expression."""
        return self.__eq__(other)

    def __bool__(self) -> bool:
        """Reject implicit evaluation in Python control flow."""
        raise ForgeError(
            "SYMBOLIC_PYTHON_VALUE",
            "Use num() for Python control flow.",
            "model_definition",
        )

    def _binary(
        self,
        operator: Literal["+", "-", "*", "/"],
        other: Scalar,
        *,
        reverse: bool = False,
    ) -> Expression:
        left, right = self.ir, _scalar_ir(other)
        if reverse:
            left, right = right, left
        return Expression(BinaryIR(operator, left, right))


Scalar: TypeAlias = int | float | Expression


class Parameter(Expression):
    """An explicitly named editable or dependent model parameter."""

    def __init__(self, name: str, value: Scalar, *, unit: str | None = None) -> None:
        """Create a named declaration, retaining its input expression.

        Args:
            name: Public identifier.
            value: Literal or symbolic expression defining the parameter.
            unit: Optional explicit unit; otherwise infer from the name or use.
        """
        declaration = ParameterIR(
            name, _scalar_ir(value), unit_from_name(name) if unit is None else unit
        )
        super().__init__(declaration)
        authored = _AUTHORED_PARAMETERS.get()
        if authored is not None:
            authored.append(declaration)


_AUTHORED_PARAMETERS: ContextVar[list[ParameterIR] | None] = ContextVar(
    "authored_parameters", default=None
)
_NUM_READS: ContextVar[set[str] | None] = ContextVar("num_reads", default=None)


@contextmanager
def track_parameter_declarations() -> Iterator[list[ParameterIR]]:
    """Record exact declarations authored during one source compilation."""
    declarations: list[ParameterIR] = []
    token = _AUTHORED_PARAMETERS.set(declarations)
    try:
        yield declarations
    finally:
        _AUTHORED_PARAMETERS.reset(token)


@contextmanager
def track_num_reads() -> Iterator[set[str]]:
    """Collect explicit numeric snapshots within one model-load context."""
    reads: set[str] = set()
    token = _NUM_READS.set(reads)
    try:
        yield reads
    finally:
        _NUM_READS.reset(token)


def num(value: Scalar) -> int | float:
    """Return a concrete number without changing the original expression."""
    expression = _scalar_ir(value)
    reads = _NUM_READS.get()
    if reads is not None:
        reads.update(_parameter_names(expression))
    number = expression.evaluate()
    return int(number) if number.is_integer() else number


def half(value: Scalar) -> Scalar:
    """Return one half, preserving symbolic dependencies."""
    return value / 2


def midpoint(a: Scalar, b: Scalar) -> Scalar:
    """Return the mean of two values without flattening expressions."""
    return half(a + b)


def dimension_value(value: Scalar) -> float | ScalarIR:
    """Convert an authored scalar into the neutral dimension input."""
    return value.ir if isinstance(value, Expression) else value


def round_dimension(
    r: Scalar | None,
    d: Scalar | None,
    *,
    as_radius: bool = False,
    allow_omitted: bool = False,
    label: str = "size",
) -> float | ScalarIR:
    """Normalize one authored radius or diameter without freezing expressions."""
    if r is not None and d is not None:
        raise invalid_dimension(label, "exactly one radius or diameter")
    if r is None and d is None:
        if allow_omitted:
            return 0
        raise invalid_dimension(label, "one radius or diameter")
    value = r if r is not None else d
    assert value is not None
    scalar = dimension_value(value)
    if isinstance(scalar, bool) or not isinstance(scalar, (int, float, ScalarIR)):
        raise invalid_dimension(label, "a number or scalar expression (not bool)")
    factor = 1.0
    if r is not None and not as_radius:
        factor = 2.0
    elif d is not None and as_radius:
        factor = 0.5
    if factor == 1:
        return scalar
    try:
        return scale_scalar(scalar, factor)
    except OverflowError as error:
        raise invalid_dimension(label, "finite") from error


def bind_parameter(name: str, value: object) -> object:
    """Publish numeric inputs; preserve enum choices and fixed constants."""
    if isinstance(value, Enum):
        return value
    if name.isupper():
        unit = unit_from_name(name)
        if (
            unit not in (None, "")
            and isinstance(value, (int, float))
            and not isinstance(value, bool)
        ):
            assert unit is not None
            return Expression(DimensionedLiteralIR(value, unit))
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return Parameter(name, value)
    return value


def bind_root_value(
    name: str, value: object, declare: Callable[[Parameter], None] | None
) -> object:
    """Publish only eligible root inputs without changing authored identity."""
    if declare is None or name.startswith("_") or name.isupper():
        return value
    result = value if isinstance(value, Expression) else bind_parameter(name, value)
    if isinstance(result, Parameter):
        declare(result)
    return result


def scalar_function(
    name: Literal["min", "max", "sqrt", "abs", "round", "floor", "atan"],
    values: tuple[Scalar, ...],
) -> Scalar:
    """Build a scalar math expression without importing the public facade."""
    inputs = tuple(dimension_value(value) for value in values)
    expression = FunctionIR(
        name,
        tuple(
            value if isinstance(value, ScalarIR) else LiteralIR(value)
            for value in inputs
        ),
    )
    if any(isinstance(value, ScalarIR) for value in inputs):
        return Expression(expression)
    return expression.evaluate()


def _parameter_names(value: ScalarIR) -> set[str]:
    if isinstance(value, ParameterIR):
        return {value.name} | _parameter_names(value.expression)
    if isinstance(value, BinaryIR):
        return _parameter_names(value.left) | _parameter_names(value.right)
    if isinstance(value, FunctionIR):
        return set().union(*(_parameter_names(arg) for arg in value.arguments))
    if isinstance(value, NegateIR):
        return _parameter_names(value.operand)
    return set()


def _scalar_ir(value: Scalar) -> ScalarIR:
    if isinstance(value, Expression):
        return value.ir
    return LiteralIR(value)
