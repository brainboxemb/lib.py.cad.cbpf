"""Neutral scalar coordinate validation shared by authored geometry."""

import math

from forge.ir.scalar import ScalarIR, add_scalar, scalar_value, scale_scalar
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ
from forge.shared.geometry.rotation import Matrix3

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


def scalar_rotation_angles(x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ScalarXYZ:
    """Validate authored rotation angles in degrees."""
    try:
        return scalar_coordinates(x, y, z)
    except ForgeError as error:
        raise ForgeError(
            "INVALID_ROTATION",
            "Rotation angles must be finite numeric degrees (not bool).",
            "model_definition",
        ) from error


def add_xyz(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    """Add coordinates without discarding scalar expressions."""
    return add_scalar(a[0], b[0]), add_scalar(a[1], b[1]), add_scalar(a[2], b[2])


def subtract_xyz(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    """Subtract coordinates without discarding scalar expressions."""
    return (
        add_scalar(a[0], scale_scalar(b[0], -1)),
        add_scalar(a[1], scale_scalar(b[1], -1)),
        add_scalar(a[2], scale_scalar(b[2], -1)),
    )


def scale_xyz(value: ScalarValue, direction: XYZ) -> ScalarXYZ:
    """Scale a direction using cardinal-snapped coefficients."""
    x, y, z = direction
    return (
        scale_scalar(value, _factor(x)),
        scale_scalar(value, _factor(y)),
        scale_scalar(value, _factor(z)),
    )


def project_xyz(point: ScalarXYZ, direction: tuple[float, ...]) -> ScalarValue:
    """Project symbolic coordinates using cardinal-snapped coefficients."""
    x, y, z = (
        scale_scalar(value, _factor(factor))
        for value, factor in zip(point, direction, strict=True)
    )
    return add_scalar(add_scalar(x, y), z)


def rotate_xyz(matrix: Matrix3, point: ScalarXYZ) -> ScalarXYZ:
    """Rotate scalar coordinates using cardinal-snapped coefficients."""
    return (
        project_xyz(point, matrix[0]),
        project_xyz(point, matrix[1]),
        project_xyz(point, matrix[2]),
    )


def rotate_vector(matrix: Matrix3, vector: XYZ) -> XYZ:
    """Rotate a literal vector using the same cardinal convention."""
    x, y, z = rotate_xyz(matrix, vector)
    return scalar_value(x), scalar_value(y), scalar_value(z)


def _factor(value: float) -> float:
    for exact in (-1.0, 0.0, 1.0):
        if math.isclose(value, exact, abs_tol=1e-12, rel_tol=0):
            return exact
    return value
