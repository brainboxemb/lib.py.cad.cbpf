"""Neutral scalar coordinate validation shared by authored geometry."""

import math

from forge.ir.scalar import ScalarIR, scalar_value
from forge.shared.diagnostics import ForgeError

ScalarValue = float | ScalarIR
ScalarXYZ = tuple[ScalarValue, ScalarValue, ScalarValue]


def coordinate(value: float, name: str) -> float:
    """Require a finite literal coordinate without coercing booleans."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        offset = math.nan
    else:
        try:
            offset = float(value)
        except OverflowError:
            offset = math.nan
    if not math.isfinite(offset):
        raise ForgeError(
            "INVALID_TRANSLATION",
            f"Translation offset {name} must be a finite int or float (not bool).",
            "model_definition",
            details={"coordinate": name},
        )
    return offset


def scalar_coordinates(x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ScalarXYZ:
    """Validate authored coordinates without discarding expressions."""
    def checked(value: ScalarValue, name: str) -> ScalarValue:
        if isinstance(value, ScalarIR):
            coordinate(scalar_value(value), name)
            return value
        return coordinate(value, name)

    return checked(x, "x"), checked(y, "y"), checked(z, "z")


def scalar_rotation_angles(
    x: ScalarValue, y: ScalarValue, z: ScalarValue
) -> ScalarXYZ:
    """Validate authored rotation angles in degrees."""
    try:
        return scalar_coordinates(x, y, z)
    except ForgeError as error:
        raise ForgeError(
            "INVALID_ROTATION",
            "Rotation angles must be finite numeric degrees (not bool).",
            "model_definition",
        ) from error
