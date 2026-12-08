"""Named, right-handed sketch planes and immutable authored transformations."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from cbpf.shared.geometry.frame import Frame


class Plane(str, Enum):
    """Standard right-handed sketch planes with positive named local axes."""

    XY = "XY"
    XZ = "XZ"
    YZ = "YZ"

    def move(self, x: object = 0, y: object = 0, z: object = 0) -> ConstructionPlane:
        """Return a plane translated along owner-local XYZ axes in mm."""
        return ConstructionPlane(self).move(x, y, z)

    def rotate(
        self, x: object = 0, y: object = 0, z: object = 0
    ) -> ConstructionPlane:
        """Return a plane rotated in degrees about its own origin."""
        return ConstructionPlane(self).rotate(x, y, z)


@dataclass(frozen=True, eq=False)
class ConstructionPlane:
    """Immutable authoring value; scalar inputs are normalized by the frontend."""

    base: Plane
    moves: tuple[tuple[object, object, object], ...] = ()
    rotations: tuple[tuple[object, object, object], ...] = ()

    def move(self, x: object = 0, y: object = 0, z: object = 0) -> ConstructionPlane:
        """Translate along owner-local axes without rotating the basis."""
        return ConstructionPlane(self.base, (*self.moves, (x, y, z)), self.rotations)

    def rotate(
        self, x: object = 0, y: object = 0, z: object = 0
    ) -> ConstructionPlane:
        """Apply X, then Y, then Z about the current plane origin."""
        return ConstructionPlane(self.base, self.moves, (*self.rotations, (x, y, z)))


def standard_frame(plane: Plane) -> Frame:
    """Return the neutral standard sketch basis in owner coordinates."""
    if plane is Plane.XY:
        return Frame()
    if plane is Plane.XZ:
        return Frame(x=(1, 0, 0), y=(0, 0, 1), z=(0, -1, 0))
    return Frame(x=(0, 1, 0), y=(0, 0, 1), z=(1, 0, 0))
