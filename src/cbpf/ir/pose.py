"""Rigid occurrence pose calculation in parent coordinates."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from cbpf.ir.coordinates import ScalarXYZ, add_xyz, rotate_xyz
from cbpf.ir.scalar import scalar_value
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.rotation import Matrix3, Matrix4, multiply, rotation_matrix

if TYPE_CHECKING:
    from cbpf.ir.component import ComponentIR, OccurrenceIR, OwnerObject, PlacementIR


@dataclass(frozen=True)
class Pose:
    """Derived rigid pose; local geometry is never transformed here."""

    position: ScalarXYZ = (0, 0, 0)
    rotation: Matrix3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def apply(self, action: PlacementIR) -> Pose:
        """Apply an action with authored coordinates, not relative datums."""
        if action.xyz is None:
            raise ForgeError(
                "INVALID_PLACEMENT",
                "Relative placement requires the preceding owner poses.",
                "model_definition",
            )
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


class OwnerPoses:
    """Transient exact-identity pose state derived from one owner's chronology."""

    def __init__(self) -> None:
        """Start with no authored occurrences."""
        self._poses: dict[int, tuple[ComponentIR | OccurrenceIR, Pose]] = {}

    @classmethod
    def from_objects(cls, objects: tuple[OwnerObject, ...]) -> Self:
        """Fold the original owner entries without retaining a second history."""
        result = cls()
        for item in objects:
            result.advance(item)
        return result

    def advance(self, item: OwnerObject) -> None:
        """Initialize a definition or delegate its authored operation's effect."""
        from cbpf.ir.component import ComponentIR, OccurrenceOperationIR

        if isinstance(item, ComponentIR):
            self.set_pose(item, Pose())
        elif isinstance(item, OccurrenceOperationIR):
            item.update_poses(self)

    def __contains__(self, item: object) -> bool:
        """Recognize the exact occurrence, not an equal definition."""
        return id(item) in self._poses

    def pose_of(self, item: ComponentIR | OccurrenceIR) -> Pose:
        """Return the immutable pose at this point in the owner's chronology."""
        return self._poses[id(item)][1]

    def set_pose(self, item: ComponentIR | OccurrenceIR, pose: Pose) -> None:
        """Record one occurrence's current immutable pose."""
        self._poses[id(item)] = (item, pose)
