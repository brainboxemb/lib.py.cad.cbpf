"""Backend-neutral centered cylinder intent."""

from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import ScalarIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis, Vector


@dataclass(frozen=True)
class CylinderIR:
    """A centered cylinder with an authored Cartesian axis direction."""

    diameter: float | ScalarIR
    height: float | ScalarIR
    axis: Axis | Vector | str = Axis.Z

    def __post_init__(self) -> None:
        """Validate dimensions and reject invalid or zero directions."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "d")
        )
        object.__setattr__(self, "height", positive_scalar_dimension(self.height, "h"))
        axis = self.axis
        if not isinstance(axis, Vector):
            try:
                axis = Axis(axis)
            except (TypeError, ValueError) as error:
                raise ForgeError(
                    "INVALID_AXIS",
                    "Expected Axis.X/Y/Z or Vector.",
                    "model_definition",
                ) from error
        axis.unit_vector()
        object.__setattr__(self, "axis", axis)

    def to_dict(self) -> dict[str, object]:
        """Return dimensions and the authored axis without losing magnitude."""
        axis = self.axis
        return {
            "type": "cylinder",
            "diameter": dimension_dict(self.diameter),
            "height": dimension_dict(self.height),
            "axis": [axis.x, axis.y, axis.z] if isinstance(axis, Vector) else axis,
        }
