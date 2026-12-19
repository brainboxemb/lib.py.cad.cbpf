"""Authored circle profile."""

from dataclasses import dataclass, replace
from typing import Literal, Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import SketchEntityIR, validate_position
from cbpf.ir.scalar import ScalarIR


@dataclass(frozen=True)
class Circle2DIR(SketchEntityIR):
    """Circle in sketch-local coordinates."""

    diameter: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "diameter")
        )
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def solver_curve_kind(self) -> Literal["circle"]:
        """Identify a complete circular curve for sketch relationships."""
        return "circle"

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Expose the exact original center coordinates and diameter."""
        return (*self.position, self.diameter)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "circle2d",
            "diameter": dimension_dict(self.diameter),
            "position": [dimension_dict(value) for value in self.position],
        }
