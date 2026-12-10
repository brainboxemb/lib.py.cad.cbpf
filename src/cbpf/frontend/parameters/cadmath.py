"""Symbolic CAD mathematics over ordinary numbers or editable parameters."""

from cbpf.frontend.parameters.expressions import Scalar, scalar_function


def min(*values: Scalar) -> Scalar:
    """Return the smallest of at least two scalar values."""
    return scalar_function("min", values)


def max(*values: Scalar) -> Scalar:
    """Return the largest of at least two scalar values."""
    return scalar_function("max", values)


def sqrt(value: Scalar) -> Scalar:
    """Return the nonnegative square root of a unitless value."""
    return scalar_function("sqrt", (value,))


def abs(value: Scalar) -> Scalar:
    """Return the magnitude, preserving the dimensional role."""
    return scalar_function("abs", (value,))


def round(value: Scalar) -> Scalar:
    """Round to the nearest integer, with ties away from zero."""
    return scalar_function("round", (value,))


def floor(value: Scalar) -> Scalar:
    """Round a unitless value down to an integer."""
    return scalar_function("floor", (value,))


def atan(value: Scalar) -> Scalar:
    """Return the inverse tangent of a unitless value, in degrees."""
    return scalar_function("atan", (value,))


__all__ = ["min", "max", "sqrt", "abs", "round", "floor", "atan"]
