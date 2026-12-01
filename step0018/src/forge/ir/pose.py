"""Rigid occurrence pose calculation in parent coordinates."""

import math
from dataclasses import dataclass

from forge.ir.component import PlacementIR

Matrix3 = tuple[tuple[float, ...], ...]
Matrix4 = tuple[tuple[float, ...], ...]


@dataclass(frozen=True)
class Pose:
    """Derived rigid pose; local geometry is never transformed here."""

    position: tuple[float, float, float] = (0, 0, 0)
    rotation: Matrix3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def apply(self, action: PlacementIR) -> "Pose":
        """Evaluate one ordered placement action."""
        x, y, z = action.xyz
        if action.operation == "move":
            a, b, c = self.position
            return Pose((a + x, b + y, c + z), self.rotation)
        if action.operation == "rotate":
            return Pose(self.position, _multiply(_rotation(action.xyz), self.rotation))
        rotation = (
            self.rotation if action.rotation is None else _rotation(action.rotation)
        )
        return Pose(action.xyz, rotation)

    def matrix(self) -> Matrix4:
        """Return a row-major homogeneous transform."""
        return tuple(
            (*row, self.position[i]) for i, row in enumerate(self.rotation)
        ) + ((0, 0, 0, 1),)


def _rotation(angles: tuple[float, float, float]) -> Matrix3:
    x, y, z = (math.radians(a) for a in angles)
    cx, sx = _trig(x)
    cy, sy = _trig(y)
    cz, sz = _trig(z)
    rx = ((1, 0, 0), (0, cx, -sx), (0, sx, cx))
    ry = ((cy, 0, sy), (0, 1, 0), (-sy, 0, cy))
    rz = ((cz, -sz, 0), (sz, cz, 0), (0, 0, 1))
    return _multiply(rz, _multiply(ry, rx))


def _multiply(left: Matrix3, right: Matrix3) -> Matrix3:
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def _trig(angle: float) -> tuple[float, float]:
    c, s = math.cos(angle), math.sin(angle)
    return (0.0 if abs(c) < 1e-15 else c, 0.0 if abs(s) < 1e-15 else s)
