"""Authored ellipse profile."""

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
class Ellipse2DIR(SketchEntityIR):
    """Centered exact ellipse with independent local X/Y diameters."""

    length: float | ScalarIR
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate a noncircular ellipse and its local position."""
        for name in ("length", "width"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if scalar_value(self.length) == scalar_value(self.width):
            raise invalid_contour("Use Circle2D for equal ellipse dimensions.")
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Retain authored X and Y dimensions, independent of major axis."""
        return {
            "type": "ellipse2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "position": [dimension_dict(value) for value in self.position],
        }
