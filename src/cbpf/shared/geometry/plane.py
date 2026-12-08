"""Named, right-handed sketch planes and immutable authored transformations."""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from typing import Protocol, runtime_checkable

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import Frame


@runtime_checkable
class ScalarExpression(Protocol):
    """Structural authoring expression without a shared-to-frontend import."""

    @property
    def ir(self) -> object:
        """Return the opaque expression for frontend normalization."""
        ...


PlaneArgument = float | ScalarExpression


class Plane(str, Enum):
    """Standard right-handed sketch planes with positive named local axes."""

    XY = "XY"
    XZ = "XZ"
    YZ = "YZ"

    def move(
        self, x: PlaneArgument = 0, y: PlaneArgument = 0, z: PlaneArgument = 0
    ) -> ConstructionPlane:
        """Return a plane translated along owner-local XYZ axes in mm."""
        return ConstructionPlane(self).move(x, y, z)

    def rotate(
        self, x: PlaneArgument = 0, y: PlaneArgument = 0, z: PlaneArgument = 0
    ) -> ConstructionPlane:
        """Return a plane rotated in degrees about its own origin."""
        return ConstructionPlane(self).rotate(x, y, z)


@dataclass(frozen=True, eq=False)
class ConstructionPlane:
    """Immutable authoring value; scalar inputs are normalized by the frontend."""

    base: Plane
    moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...] = ()
    rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...] = ()

    def __post_init__(self) -> None:
        """Reject invalid literals and mutable or malformed coordinate groups."""
        if not isinstance(self.base, Plane):
            raise _invalid_plane()
        for groups in (self.moves, self.rotations):
            if not isinstance(groups, tuple):
                raise _invalid_plane()
            for values in groups:
                if not isinstance(values, tuple) or len(values) != 3:
                    raise _invalid_plane()
                for value in values:
                    if isinstance(value, (int, float)):
                        if isinstance(value, bool) or not math.isfinite(value):
                            raise _invalid_plane()
                    elif not isinstance(value, ScalarExpression):
                        raise _invalid_plane()

    def move(
        self, x: PlaneArgument = 0, y: PlaneArgument = 0, z: PlaneArgument = 0
    ) -> ConstructionPlane:
        """Translate along owner-local axes without rotating the basis."""
        return ConstructionPlane(self.base, (*self.moves, (x, y, z)), self.rotations)

    def rotate(
        self, x: PlaneArgument = 0, y: PlaneArgument = 0, z: PlaneArgument = 0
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


def _invalid_plane() -> ForgeError:
    return ForgeError(
        "INVALID_PLANE",
        "Expected finite numeric or symbolic plane coordinates.",
        "model_definition",
    )
