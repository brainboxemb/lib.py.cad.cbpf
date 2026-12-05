"""Rigid occurrence pose calculation in parent coordinates."""

from dataclasses import dataclass

from forge.ir.component import PlacementIR
from forge.ir.scalar import scalar_value
from forge.shared.geometry.rotation import Matrix3, Matrix4, multiply, rotation_matrix


@dataclass(frozen=True)
class Pose:
    """Derived rigid pose; local geometry is never transformed here."""

    position: tuple[float, float, float] = (0, 0, 0)
    rotation: Matrix3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def apply(self, action: PlacementIR) -> "Pose":
        """Evaluate one ordered placement action."""
        x, y, z = (scalar_value(value) for value in action.xyz)
        if action.operation == "move":
            a, b, c = self.position
            return Pose((a + x, b + y, c + z), self.rotation)
        if action.operation == "rotate":
            return Pose(
                self.position, multiply(rotation_matrix((x, y, z)), self.rotation)
            )
        rotation = (
            self.rotation
            if action.rotation is None
            else rotation_matrix(action.rotation)
        )
        return Pose((x, y, z), rotation)

    def matrix(self) -> Matrix4:
        """Return a row-major homogeneous transform."""
        return tuple(
            (*row, self.position[i]) for i, row in enumerate(self.rotation)
        ) + ((0, 0, 0, 1),)
