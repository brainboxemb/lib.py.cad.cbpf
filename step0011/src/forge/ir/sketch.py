"""Immutable authored 2D entities and their sketch owner."""

import math
from dataclasses import dataclass

from forge.diagnostics import ForgeError
from forge.geometry.plane import Plane
from forge.ir.dimensions import positive_dimension


@dataclass(frozen=True)
class Rectangle2DIR:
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
class Circle2DIR:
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
class SketchIR:
    """One named sketch containing ordered authored entities.

    Entity identity is its index within this immutable owner.
    """

    name: str
    plane: Plane
    entities: tuple[Rectangle2DIR | Circle2DIR, ...]

    def __post_init__(self) -> None:
        """Validate sketch metadata and immutable entity collection."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_SKETCH", "Expected a sketch name.", "model_definition"
            )
        if not isinstance(self.plane, Plane):
            raise ForgeError("INVALID_SKETCH", "Expected a Plane.", "model_definition")
        if not isinstance(self.entities, tuple) or not all(
            isinstance(entity, (Rectangle2DIR, Circle2DIR)) for entity in self.entities
        ):
            raise ForgeError(
                "INVALID_SKETCH", "Expected typed entities.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Serialize independently of any solid or extrusion."""
        return {
            "type": "sketch",
            "name": self.name,
            "plane": self.plane.value,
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
