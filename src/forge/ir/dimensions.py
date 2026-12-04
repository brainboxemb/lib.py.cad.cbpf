"""Shared validation for literal primitive dimensions."""

import math

from forge.ir.scalar import ScalarIR
from forge.shared.diagnostics import ForgeError, invalid_dimension


def positive_dimension(value: float, name: str) -> float:
    """Return a finite positive dimension, rejecting bool and non-numbers."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise invalid_dimension(name, "an int or float (not bool)")
    try:
        dimension = float(value)
    except OverflowError as error:
        raise invalid_dimension(name, "finite") from error
    if not math.isfinite(dimension) or dimension <= 0:
        raise invalid_dimension(name, "finite and positive")
    return dimension


def positive_scalar_dimension(value: float | ScalarIR, name: str) -> float | ScalarIR:
    """Validate a dimension's initial value without flattening symbolic intent."""
    if isinstance(value, ScalarIR):
        positive_dimension(value.evaluate(), name)
        return value
    return positive_dimension(value, name)


def literal_dimension(value: float | ScalarIR) -> float:
    """Require a literal for operations not yet qualified with parameters."""
    if isinstance(value, ScalarIR):
        raise ForgeError(
            "SYMBOLIC_GEOMETRY_UNSUPPORTED",
            "Symbolic bounds references and non-center anchors require a later step.",
            "model_definition",
        )
    return value


def dimension_dict(value: float | ScalarIR) -> float | dict[str, object]:
    """Serialize a dimension as a literal or typed expression."""
    return value.to_dict() if isinstance(value, ScalarIR) else value
