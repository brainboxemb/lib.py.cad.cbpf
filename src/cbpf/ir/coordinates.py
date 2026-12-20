"""Neutral scalar coordinate validation shared by authored geometry."""

import math

from cbpf.ir.scalar import (
    FunctionIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_length_by,
    scale_scalar,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ
from cbpf.shared.geometry.rotation import Matrix3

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


def negate_xyz(value: ScalarXYZ) -> ScalarXYZ:
    """Negate all coordinates while preserving scalar expressions."""
    return (
        scale_scalar(value[0], -1),
        scale_scalar(value[1], -1),
        scale_scalar(value[2], -1),
    )


def subtract_xyz(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    """Subtract coordinates without discarding scalar expressions."""
    return add_xyz(a, negate_xyz(b))


def scale_xyz(value: ScalarValue, direction: XYZ, *, snap: bool = True) -> ScalarXYZ:
    """Scale a direction using the caller's cardinal coefficient policy."""
    x, y, z = direction
    return (
        scale_scalar(value, _factor(x) if snap else x),
        scale_scalar(value, _factor(y) if snap else y),
        scale_scalar(value, _factor(z) if snap else z),
    )


def project_xyz(
    point: ScalarXYZ, direction: tuple[float, ...], *, snap: bool = True
) -> ScalarValue:
    """Project symbolic coordinates using the caller's coefficient policy."""
    x, y, z = (
        scale_scalar(value, _factor(factor) if snap else factor)
        for value, factor in zip(point, direction, strict=True)
    )
    return add_scalar(add_scalar(x, y), z)


def rotate_xyz(matrix: Matrix3, point: ScalarXYZ, *, snap: bool = True) -> ScalarXYZ:
    """Rotate scalar coordinates using the caller's coefficient policy."""
    return (
        project_xyz(point, matrix[0], snap=snap),
        project_xyz(point, matrix[1], snap=snap),
        project_xyz(point, matrix[2], snap=snap),
    )


def rotate_relative_point(point: ScalarXYZ, angles: ScalarXYZ) -> ScalarXYZ:
    """Apply ordered XYZ rotations to a symbolic relative length vector."""
    result = point
    for axis, angle in enumerate(angles):
        if angle == 0:
            continue
        if isinstance(angle, ScalarIR):
            cosine: ScalarValue = FunctionIR("cos", (angle,))
            sine: ScalarValue = FunctionIR("sin", (angle,))
        else:
            cosine = _factor(math.cos(math.radians(angle)))
            sine = _factor(math.sin(math.radians(angle)))
        i, j = (axis + 1) % 3, (axis + 2) % 3
        a, b = result[i], result[j]
        row = list(result)
        row[i] = add_scalar(
            scale_length_by(a, cosine), scale_scalar(scale_length_by(b, sine), -1)
        )
        row[j] = add_scalar(scale_length_by(a, sine), scale_length_by(b, cosine))
        result = (row[0], row[1], row[2])
    return result


def rotate_vector(matrix: Matrix3, vector: XYZ, *, snap: bool = True) -> XYZ:
    """Rotate a literal vector without changing the existing numeric policies."""
    if not snap:
        return (
            sum(a * b for a, b in zip(matrix[0], vector, strict=True)),
            sum(a * b for a, b in zip(matrix[1], vector, strict=True)),
            sum(a * b for a, b in zip(matrix[2], vector, strict=True)),
        )
    x, y, z = rotate_xyz(matrix, vector)
    return scalar_value(x), scalar_value(y), scalar_value(z)


def _factor(value: float) -> float:
    for exact in (-1.0, 0.0, 1.0):
        if math.isclose(value, exact, abs_tol=1e-12, rel_tol=0):
            return exact
    return value
