"""Normalize authored planar coordinates while preserving scalar identity."""

import math

from forge.frontend.parameters import Expression, dimension_value
from forge.ir.primitives2d.profile import invalid_contour, numeric_point
from forge.ir.scalar import ScalarIR

Point = tuple[float | ScalarIR, float | ScalarIR]


def point2d(value: object) -> Point:
    """Validate an authored XY point without flattening scalar expressions."""
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise invalid_contour("Expected an XY point.")
    x, y = value
    if not all(
        isinstance(v, (int, float, Expression)) and not isinstance(v, bool)
        for v in (x, y)
    ):
        raise invalid_contour("Expected finite XY coordinates.")
    assert isinstance(x, (int, float, Expression))
    assert isinstance(y, (int, float, Expression))
    result = (dimension_value(x), dimension_value(y))
    if not all(math.isfinite(v) for v in numeric_point(result)):
        raise invalid_contour("Expected finite XY coordinates.")
    return result
