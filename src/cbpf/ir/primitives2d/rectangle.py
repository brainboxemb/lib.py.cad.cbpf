"""Authored rectangle profile."""

from dataclasses import dataclass, replace
from typing import Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import SketchEntityIR, validate_position
from cbpf.ir.scalar import ScalarIR


@dataclass(frozen=True)
class Rectangle2DIR(SketchEntityIR):
    """Centered rectangle in sketch-local coordinates."""

    length: float | ScalarIR
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(
            self, "length", positive_scalar_dimension(self.length, "length")
        )
        object.__setattr__(
            self, "width", positive_scalar_dimension(self.width, "width")
        )
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "rectangle2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "position": [dimension_dict(value) for value in self.position],
        }
