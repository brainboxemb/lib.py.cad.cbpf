"""Shared rigid rotation mathematics; no modeling or backend dependencies."""

import math

Matrix3 = tuple[tuple[float, ...], ...]
Matrix4 = tuple[tuple[float, ...], ...]


def about_point(
    angles: tuple[float, float, float], pivot: tuple[float, float, float]
) -> Matrix4:
    """Return a row-major rigid matrix fixing the supplied pivot."""
    rotation = rotation_matrix(angles)
    return tuple(
        (*row, pivot[i] - sum(row[j] * pivot[j] for j in range(3)))
        for i, row in enumerate(rotation)
    ) + ((0, 0, 0, 1),)


def rotation_matrix(angles: tuple[float, float, float]) -> Matrix3:
    """Return the right-handed XYZ Euler rotation in owner axes."""
    x, y, z = (math.radians(a) for a in angles)
    cx, sx = _trig(x)
    cy, sy = _trig(y)
    cz, sz = _trig(z)
    rx = ((1, 0, 0), (0, cx, -sx), (0, sx, cx))
    ry = ((cy, 0, sy), (0, 1, 0), (-sy, 0, cy))
    rz = ((cz, -sz, 0), (sz, cz, 0), (0, 0, 1))
    return multiply(rz, multiply(ry, rx))


def multiply(left: Matrix3, right: Matrix3) -> Matrix3:
    """Multiply two three-dimensional rotation matrices."""
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def _trig(angle: float) -> tuple[float, float]:
    c, s = math.cos(angle), math.sin(angle)
    return (0.0 if abs(c) < 1e-15 else c, 0.0 if abs(s) < 1e-15 else s)
