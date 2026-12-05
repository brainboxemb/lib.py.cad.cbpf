"""Rigid occurrence pose calculation in parent coordinates."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from forge.ir.coordinates import ScalarXYZ, add_xyz, rotate_xyz
from forge.ir.scalar import scalar_value
from forge.shared.geometry.rotation import Matrix3, Matrix4, multiply, rotation_matrix

if TYPE_CHECKING:
    from forge.ir.component import PlacementIR


@dataclass(frozen=True)
class Pose:
    """Derived rigid pose; local geometry is never transformed here."""

    position: ScalarXYZ = (0, 0, 0)
    rotation: Matrix3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def apply(self, action: PlacementIR) -> Pose:
        """Apply one ordered placement action without freezing translations."""
        if action.operation == "move":
            return Pose(add_xyz(self.position, action.xyz), self.rotation)
        if action.operation == "rotate":
            x, y, z = (scalar_value(value) for value in action.xyz)
            return Pose(
                self.position, multiply(rotation_matrix((x, y, z)), self.rotation)
            )
        rotation = (
            self.rotation
            if action.rotation is None
            else rotation_matrix(action.rotation)
        )
        return Pose(action.xyz, rotation)

    def compose(self, child: Pose) -> Pose:
        """Compose a child pose in this pose's local coordinate system."""
        return Pose(
            add_xyz(self.position, rotate_xyz(self.rotation, child.position)),
            multiply(self.rotation, child.rotation),
        )

    def matrix(self) -> Matrix4:
        """Evaluate a row-major homogeneous transform at the numeric boundary."""
        return tuple(
            (*row, scalar_value(self.position[i]))
            for i, row in enumerate(self.rotation)
        ) + ((0, 0, 0, 1),)
