"""Backend-neutral centered sphere intent."""

from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import ScalarIR


@dataclass(frozen=True)
class SphereIR:
    """A centered sphere defined by its positive radius in millimeters."""

    radius: float | ScalarIR

    def __post_init__(self) -> None:
        """Validate the radius."""
        object.__setattr__(
            self, "radius", positive_scalar_dimension(self.radius, "radius")
        )

    def to_dict(self) -> dict[str, object]:
        """Return the sphere inspection representation."""
        return {"type": "sphere", "radius": dimension_dict(self.radius)}
