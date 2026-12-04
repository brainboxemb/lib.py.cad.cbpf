"""Immutable Cartesian vector values."""

import math
from dataclasses import dataclass

from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class Vector:
    """A finite Cartesian vector retaining its original magnitude.

    Components are not angles. A zero vector is valid, but not a direction.
    """

    x: float
    y: float
    z: float

    def __post_init__(self) -> None:
        """Validate and normalize component types without scaling the vector."""
        for name in ("x", "y", "z"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ForgeError(
                    "INVALID_VECTOR",
                    "Expected numeric XYZ components.",
                    "model_definition",
                )
            try:
                component = float(value)
            except OverflowError as error:
                raise ForgeError(
                    "INVALID_VECTOR",
                    "Expected finite XYZ components.",
                    "model_definition",
                ) from error
            if not math.isfinite(component):
                raise ForgeError(
                    "INVALID_VECTOR",
                    "Expected finite XYZ components.",
                    "model_definition",
                )
            object.__setattr__(self, name, component)

    def unit_vector(self) -> tuple[float, float, float]:
        """Return the unit direction without changing this vector."""
        scale = max(abs(self.x), abs(self.y), abs(self.z))
        if scale == 0:
            raise ForgeError(
                "INVALID_AXIS", "A direction cannot be zero.", "model_definition"
            )
        x, y, z = self.x / scale, self.y / scale, self.z / scale
        length = math.sqrt(x * x + y * y + z * z)
        return (x / length, y / length, z / length)
