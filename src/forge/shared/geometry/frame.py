"""Internal Cartesian frame mathematics for object-owned datums."""

from __future__ import annotations

import math
from dataclasses import dataclass

XYZ = tuple[float, float, float]


@dataclass(frozen=True)
class Frame:
    """A right-handed orthonormal frame at a point."""

    point: XYZ = (0, 0, 0)
    x: XYZ = (1, 0, 0)
    y: XYZ = (0, 1, 0)
    z: XYZ = (0, 0, 1)

    @classmethod
    def from_axis(cls, point: XYZ, axis: XYZ) -> Frame:
        """Rotate canonical +Z to axis by the shortest rotation."""
        u, v, w = axis
        if w == -1 and u == 0 and v == 0:
            return cls(point, (1, 0, 0), (0, -1, 0), (0, 0, -1))
        radial = math.hypot(u, v)
        if radial == 0:
            return cls(point)
        a, b = u / radial, v / radial
        return cls(
            point,
            (1 - a * a * (1 - w), -a * b * (1 - w), -u),
            (-a * b * (1 - w), 1 - b * b * (1 - w), -v),
            axis,
        )

    def cardinal(self, normal: XYZ) -> Frame:
        """Orient a datum along a local cardinal normal, with zero origin."""
        tangent = self.y if normal[0] else self.x
        z = self.vector(normal)
        return Frame((0, 0, 0), tangent, cross(z, tangent), z)

    def vector(self, local: XYZ) -> XYZ:
        """Express a local displacement in world coordinates."""
        u, v, w = local
        return (
            u * self.x[0] + v * self.y[0] + w * self.z[0],
            u * self.x[1] + v * self.y[1] + w * self.z[1],
            u * self.x[2] + v * self.y[2] + w * self.z[2],
        )

    def local(self, world: XYZ) -> XYZ:
        """Express a world displacement in local coordinates."""
        return (dot(world, self.x), dot(world, self.y), dot(world, self.z))

    def translated(self, offset: XYZ) -> Frame:
        """Translate this frame without changing its orientation."""
        return Frame(add(self.point, offset), self.x, self.y, self.z)

    def mated(self) -> Frame:
        """Reverse the outward normal and retain the X tangent."""
        return Frame(self.point, self.x, scale(self.y, -1), scale(self.z, -1))

    def mapped(self, source: Frame, target: Frame) -> Frame:
        """Apply the rigid mapping taking source onto target."""
        return Frame(
            add(
                target.point, target.vector(source.local(sub(self.point, source.point)))
            ),
            target.vector(source.local(self.x)),
            target.vector(source.local(self.y)),
            target.vector(source.local(self.z)),
        )


def add(a: XYZ, b: XYZ) -> XYZ:
    """Add Cartesian vectors."""
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a: XYZ, b: XYZ) -> XYZ:
    """Subtract Cartesian vectors."""
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def scale(a: XYZ, factor: float) -> XYZ:
    """Scale a Cartesian vector."""
    return (a[0] * factor, a[1] * factor, a[2] * factor)


def dot(a: XYZ, b: XYZ) -> float:
    """Return the scalar product."""
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a: XYZ, b: XYZ) -> XYZ:
    """Return the right-handed cross product."""
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )
