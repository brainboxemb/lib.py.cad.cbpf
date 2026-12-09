"""Principal Cartesian axis selectors."""

from enum import Enum

from cbpf.shared.geometry.vector import Vector


class Axis(str, Enum):
    """Select the positive X, Y or Z direction in the applicable frame."""

    X = "X"
    Y = "Y"
    Z = "Z"

    def __neg__(self) -> Vector:
        """Return the opposite unit vector, preserving positive zero components."""
        x, y, z = self.unit_vector()
        return Vector(0.0 - x, 0.0 - y, 0.0 - z)

    def unit_vector(self) -> tuple[float, float, float]:
        """Return the unit Cartesian direction."""
        return {
            Axis.X: (1.0, 0.0, 0.0),
            Axis.Y: (0.0, 1.0, 0.0),
            Axis.Z: (0.0, 0.0, 1.0),
        }[self]
