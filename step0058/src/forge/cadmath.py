"""Symbolic CAD mathematics over ordinary numbers or editable parameters."""

from typing import Literal

from forge.frontend.parameters import Expression, Scalar, dimension_value
from forge.ir.scalar import FunctionIR, LiteralIR, ScalarIR


def min(*values: Scalar) -> Scalar:
    """Return the smallest of at least two scalar values."""
    return _function("min", values)


def max(*values: Scalar) -> Scalar:
    """Return the largest of at least two scalar values."""
    return _function("max", values)


def sqrt(value: Scalar) -> Scalar:
    """Return the nonnegative square root of a unitless value."""
    return _function("sqrt", (value,))


def abs(value: Scalar) -> Scalar:
    """Return the magnitude, preserving the dimensional role."""
    return _function("abs", (value,))


def round(value: Scalar) -> Scalar:
    """Round to the nearest integer, with ties away from zero."""
    return _function("round", (value,))


def floor(value: Scalar) -> Scalar:
    """Round a unitless value down to an integer."""
    return _function("floor", (value,))


def atan(value: Scalar) -> Scalar:
    """Return the inverse tangent of a unitless value, in degrees."""
    return _function("atan", (value,))


def _function(
    name: Literal["min", "max", "sqrt", "abs", "round", "floor", "atan"],
    values: tuple[Scalar, ...],
) -> Scalar:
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


__all__ = ["min", "max", "sqrt", "abs", "round", "floor", "atan"]
