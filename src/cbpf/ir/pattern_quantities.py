"""Original-inclusive pattern quantities independent of geometry ownership."""

import math

from cbpf.ir.dimensions import positive_dimension
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.shared.diagnostics import ForgeError


def pattern_scalar(
    value: float | ScalarIR,
    *,
    code: str,
    signed: bool = False,
    dimension_name: str | None = None,
) -> float:
    """Validate an initial pitch or other nonzero scalar without freezing it.

    A named positive dimension retains the existing dimension diagnostic.
    Signed sketch quantities validate their magnitude and preserve their sign.
    """
    initial = scalar_value(value)
    negative = (
        signed
        and isinstance(initial, (int, float))
        and not isinstance(initial, bool)
        and initial < 0
    )
    try:
        magnitude = positive_dimension(
            -initial if negative else initial, dimension_name or "pattern quantity"
        )
    except ForgeError as error:
        if dimension_name is not None:
            raise
        if isinstance(initial, bool) or not isinstance(initial, (int, float)):
            message = "Expected a scalar."
        elif signed:
            message = "Expected a finite nonzero scalar."
        else:
            message = "Invalid pattern distance."
        raise ForgeError(code, message, "model_definition") from error
    return -magnitude if negative else magnitude


def pattern_count(
    value: float | ScalarIR,
    *,
    code: str,
    dimension_name: str | None = None,
) -> int:
    """Read the original-inclusive integer quantity shared by all domains."""
    result = pattern_scalar(
        value, code=code, signed=dimension_name is None, dimension_name=dimension_name
    )
    if not 1 <= result <= 500 or not result.is_integer():
        label = "Count" if dimension_name is not None else "Pattern count"
        raise ForgeError(
            code, f"{label} must be an integer from 1 to 500.", "model_definition"
        )
    return int(result)


def pattern_counts(values: tuple[float | ScalarIR, ...], *, code: str) -> list[int]:
    """Validate each axis and the total original-inclusive grid quantity."""
    counts = [pattern_count(value, code=code) for value in values]
    if math.prod(counts) > 500:
        raise ForgeError(
            code, "A grid may contain at most 500 instances.", "model_definition"
        )
    return counts


def linear_pitch(
    count: float | ScalarIR,
    spacing: float | ScalarIR | None,
    extent: float | ScalarIR | None,
    *,
    code: str,
) -> float:
    """Evaluate the existing linear distance choice for initial position checks.

    A count-one extent has no gap; return zero only for numerical inspection,
    never as an authored or runtime spacing expression.
    """
    if (spacing is None) == (extent is None):
        raise ForgeError(
            code, "Specify exactly one of spacing or extent.", "model_definition"
        )
    distance = spacing if extent is None else extent
    if isinstance(distance, bool) or not isinstance(distance, (int, float, ScalarIR)):
        raise ForgeError(code, "Expected a scalar distance.", "model_definition")
    try:
        value = pattern_scalar(distance, code=code, signed=extent is None)
    except ForgeError as error:
        if error.code != code:
            raise
        raise ForgeError(
            code, "Invalid pattern distance.", "model_definition"
        ) from error
    if extent is None:
        return value
    instances = scalar_value(count)
    return 0 if instances == 1 else value / (instances - 1)
