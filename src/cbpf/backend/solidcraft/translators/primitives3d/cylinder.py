"""Native cylinder translation."""

from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.translators.parameters import cylinder_base, native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from cbpf.ir.primitives3d.cylinder import CylinderIR
from cbpf.ir.shape import ScalarXYZ
from cbpf.shared.geometry import Axis


class CylinderTranslator(PrimitiveTranslator[CylinderIR]):
    """Own the native coordinate convention for cylinder geometry."""

    geometry_type = CylinderIR
    name = "Cylinder"

    def translate(
        self,
        geometry: CylinderIR,
        position: ScalarXYZ,
        operation: str,
        name: str | None,
    ) -> CylinderCommand:
        """Convert the placed primitive to its native command."""
        x, y, z = position
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        ux, uy, uz = axis.unit_vector()
        return CylinderCommand(
            native_scalar(geometry.diameter),
            native_scalar(geometry.height),
            (
                cylinder_base(x, geometry.height, ux),
                cylinder_base(y, geometry.height, uy),
                cylinder_base(z, geometry.height, uz),
            ),
            axis.value if isinstance(axis, Axis) else (ux, uy, uz),
            name,
            operation,
        )
