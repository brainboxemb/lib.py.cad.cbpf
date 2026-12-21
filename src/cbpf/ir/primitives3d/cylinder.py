"""Backend-neutral centered cylinder intent."""

import math
from dataclasses import dataclass

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives3d.primitive import CentrallySymmetricPrimitiveIR, ScalarXYZ
from cbpf.ir.scalar import ScalarIR, add_scalar, scale_scalar
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Axis, Vector
from cbpf.shared.geometry.frame import Frame


@dataclass(frozen=True)
class CylinderIR(CentrallySymmetricPrimitiveIR):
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

    def half_extents(self) -> ScalarXYZ:
        """Return the exact oriented cylindrical support half extents."""
        axis = Axis(self.axis) if isinstance(self.axis, str) else self.axis
        ux, uy, uz = axis.unit_vector()
        return (
            add_scalar(
                scale_scalar(self.height, abs(ux) / 2),
                scale_scalar(self.diameter, math.hypot(uy, uz) / 2),
            ),
            add_scalar(
                scale_scalar(self.height, abs(uy) / 2),
                scale_scalar(self.diameter, math.hypot(ux, uz) / 2),
            ),
            add_scalar(
                scale_scalar(self.height, abs(uz) / 2),
                scale_scalar(self.diameter, math.hypot(ux, uy) / 2),
            ),
        )

    def local_cardinal_half_extents(self) -> ScalarXYZ:
        """Return radial and axial supports before applying the authored axis."""
        radius = scale_scalar(self.diameter, 0.5)
        return radius, radius, scale_scalar(self.height, 0.5)

    def orientation_frame(self) -> Frame:
        """Return the authored axial orientation."""
        axis = Axis(self.axis) if isinstance(self.axis, str) else self.axis
        return Frame.from_axis((0, 0, 0), axis.unit_vector())

    def reoriented(self, frame: Frame) -> "CylinderIR":
        """Retain authored dimensions and use the mating frame's axis."""
        return CylinderIR(self.diameter, self.height, Vector(*frame.z))

    def to_dict(self) -> dict[str, object]:
        """Return dimensions and the authored axis without losing magnitude."""
        axis = self.axis
        return {
            "type": "cylinder",
            "diameter": dimension_dict(self.diameter),
            "height": dimension_dict(self.height),
            "axis": [axis.x, axis.y, axis.z] if isinstance(axis, Vector) else axis,
        }
