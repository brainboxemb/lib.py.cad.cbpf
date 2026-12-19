"""Backend-neutral ring torus intent."""

from dataclasses import dataclass

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives3d.primitive import CentrallySymmetricPrimitiveIR, ScalarXYZ
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value
from cbpf.shared.diagnostics import invalid_dimension


@dataclass(frozen=True)
class TorusIR(CentrallySymmetricPrimitiveIR):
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

    def half_extents(self) -> ScalarXYZ:
        """Return the support of the authored ring around local Z."""
        outer = add_scalar(self.major, self.minor)
        return (outer, outer, self.minor)

    def to_dict(self) -> dict[str, object]:
        """Retain the two authored radii."""
        return {
            "type": "torus",
            "major": dimension_dict(self.major),
            "minor": dimension_dict(self.minor),
        }
