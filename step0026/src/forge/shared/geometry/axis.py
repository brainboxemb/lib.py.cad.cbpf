"""Principal Cartesian axis selectors."""

from enum import Enum


class Axis(str, Enum):
    """Select the positive X, Y or Z direction in the applicable frame."""

    X = "X"
    Y = "Y"
    Z = "Z"

    def unit_vector(self) -> tuple[float, float, float]:
        """Return the unit Cartesian direction."""
        return {
            Axis.X: (1.0, 0.0, 0.0),
            Axis.Y: (0.0, 1.0, 0.0),
            Axis.Z: (0.0, 0.0, 1.0),
        }[self]
