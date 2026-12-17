"""Authored regular polygon profile."""

from dataclasses import dataclass, replace
from typing import Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import (
    SketchEntityIR,
    invalid_contour,
    validate_position,
)
from cbpf.ir.scalar import ScalarIR


@dataclass(frozen=True)
class RegularPolygon2DIR(SketchEntityIR):
    """Regular polygon with an unambiguous opposite-side or corner dimension."""

    sides: int
    across_flats: float | ScalarIR | None
    across_corners: float | ScalarIR | None
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Require one positive size and a fixed even side count."""
        if type(self.sides) is not int or not 4 <= self.sides <= 200 or self.sides % 2:
            raise invalid_contour("Expected an even side count from 4 to 200.")
        if (self.across_flats is None) == (self.across_corners is None):
            raise invalid_contour("Specify exactly one polygon size.")
        for name in ("across_flats", "across_corners"):
            value = getattr(self, name)
            if value is not None:
                object.__setattr__(self, name, positive_scalar_dimension(value, name))
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Keep the original chosen dimensional convention."""
        return {
            "type": "regular_polygon2d",
            "sides": self.sides,
            "across_flats": (
                None if self.across_flats is None else dimension_dict(self.across_flats)
            ),
            "across_corners": (
                None
                if self.across_corners is None
                else dimension_dict(self.across_corners)
            ),
            "position": [dimension_dict(value) for value in self.position],
        }
