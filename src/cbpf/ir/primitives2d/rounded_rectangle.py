"""Authored rounded rectangle profile."""

from dataclasses import dataclass, replace
from typing import Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import (
    SketchEntityIR,
    invalid_contour,
    validate_position,
)
from cbpf.ir.scalar import ScalarIR, scalar_value


@dataclass(frozen=True)
class RoundedRectangle2DIR(SketchEntityIR):
    """Centered rectangle with four equal exact corner radii."""

    length: float | ScalarIR
    width: float | ScalarIR
    radius: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate positive dimensions and a nondegenerate corner radius."""
        for name in ("length", "width", "radius"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if 2 * scalar_value(self.radius) >= min(
            scalar_value(self.length), scalar_value(self.width)
        ):
            raise invalid_contour("Radius must be less than half the shorter side.")
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Retain the native rounded-rectangle design intent."""
        return {
            "type": "rounded_rectangle2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "radius": dimension_dict(self.radius),
            "position": [dimension_dict(value) for value in self.position],
        }
