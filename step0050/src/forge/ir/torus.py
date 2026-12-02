"""Backend-neutral ring torus intent."""

from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import ScalarIR, scalar_value
from forge.shared.diagnostics import invalid_dimension


@dataclass(frozen=True)
class TorusIR:
    """A ring torus centered around its local Z axis."""

    major: float | ScalarIR
    minor: float | ScalarIR

    def __post_init__(self) -> None:
        """Validate the positive radii and ring topology."""
        object.__setattr__(
            self, "major", positive_scalar_dimension(self.major, "major")
        )
        object.__setattr__(
            self, "minor", positive_scalar_dimension(self.minor, "minor")
        )
        if scalar_value(self.minor) >= scalar_value(self.major):
            raise invalid_dimension("minor", "smaller than major")

    def to_dict(self) -> dict[str, object]:
        """Retain the two authored radii."""
        return {
            "type": "torus",
            "major": dimension_dict(self.major),
            "minor": dimension_dict(self.minor),
        }
