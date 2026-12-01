"""Shared validation for literal primitive dimensions."""

import math

from forge.shared.diagnostics import invalid_dimension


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
