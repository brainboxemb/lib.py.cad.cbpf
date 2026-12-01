"""Immutable authored 2D entities and their sketch owner."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING

from forge.ir.dimensions import positive_dimension
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.plane import Plane


if TYPE_CHECKING:
    from forge.ir.shape import Face, Reference


class ProfileIR:
    """Base for immutable planar material expressions."""

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored expression."""
        raise NotImplementedError


@dataclass(frozen=True)
class Rectangle2DIR(ProfileIR):
    """Centered rectangle in sketch-local coordinates."""

    length: float
    width: float
    position: tuple[float, float] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(self, "length", positive_dimension(self.length, "length"))
        object.__setattr__(self, "width", positive_dimension(self.width, "width"))
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "rectangle2d",
            "length": self.length,
            "width": self.width,
            "position": list(self.position),
        }


@dataclass(frozen=True)
class Circle2DIR(ProfileIR):
    """Circle in sketch-local coordinates."""

    diameter: float
    position: tuple[float, float] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(
            self, "diameter", positive_dimension(self.diameter, "diameter")
        )
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "circle2d",
            "diameter": self.diameter,
            "position": list(self.position),
        }


@dataclass(frozen=True)
class Boolean2DIR(ProfileIR):
    """Planar set operation, distinct from a collection of sketch contours."""

    operation: str
    left: ProfileIR
    right: ProfileIR

    def __post_init__(self) -> None:
        """Reject invalid operations and non-planar operands."""
        if self.operation not in {"join", "cut", "intersect"} or not all(
            isinstance(operand, ProfileIR) for operand in (self.left, self.right)
        ):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected two planar profiles.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Preserve both operands and the authored operation."""
        return {
            "type": "boolean2d",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


@dataclass(frozen=True)
class ProfileMoveIR(ProfileIR):
    """Translate a planar expression without changing either operand."""

    source: ProfileIR
    offset: tuple[float, float]

    def __post_init__(self) -> None:
        """Validate local displacement."""
        _validate_position(self.offset)

    def to_dict(self) -> dict[str, object]:
        """Serialize the independent placement."""
        return {
            "type": "profile_move",
            "source": self.source.to_dict(),
            "offset": list(self.offset),
        }


@dataclass(frozen=True)
class SketchIR:
    """One named sketch containing ordered authored entities.

    Entity identity is its index within this immutable owner.
    """

    name: str
    plane: Plane | Reference | Face
    entities: tuple[Rectangle2DIR | Circle2DIR, ...]

    def __post_init__(self) -> None:
        """Validate sketch metadata and immutable entity collection."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_SKETCH", "Expected a sketch name.", "model_definition"
            )
        from forge.ir.shape import Face, Reference

        if not isinstance(self.plane, (Plane, Reference, Face)):
            raise ForgeError(
                "INVALID_SKETCH",
                "Expected a Plane, object datum or Face.",
                "model_definition",
            )
        if not isinstance(self.entities, tuple) or not all(
            isinstance(entity, (Rectangle2DIR, Circle2DIR)) for entity in self.entities
        ):
            raise ForgeError(
                "INVALID_SKETCH", "Expected typed entities.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Serialize independently of any solid or extrusion."""
        from forge.ir.shape import Face

        plane: str | dict[str, object]
        if isinstance(self.plane, Plane):
            plane = self.plane.value
        elif isinstance(self.plane, Face):
            plane = {
                "type": "face",
                "owner": self.plane.owner.to_dict(),
                "selector": self.plane.selector.value,
            }
        else:
            plane = {"type": "datum", **self.plane.to_dict()}
        return {
            "type": "sketch",
            "name": self.name,
            "plane": plane,
            "entities": [entity.to_dict() for entity in self.entities],
        }


def _validate_position(position: tuple[float, float]) -> None:
    if (
        not isinstance(position, tuple)
        or len(position) != 2
        or not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
            for value in position
        )
    ):
        raise ForgeError(
            "INVALID_TRANSLATION", "Expected finite XY position.", "model_definition"
        )
