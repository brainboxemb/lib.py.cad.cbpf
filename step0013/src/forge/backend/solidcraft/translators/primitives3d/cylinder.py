"""Native cylinder translation."""

from forge.backend.solidcraft.commands.cylinder import CylinderCommand
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.shared.geometry import Axis
from forge.shared.geometry.frame import XYZ
from forge.ir.cylinder import CylinderIR


class CylinderTranslator(PrimitiveTranslator[CylinderIR]):
    """Own the native coordinate convention for cylinder geometry."""

    geometry_type = CylinderIR
    name = "Cylinder"

    def translate(
        self, geometry: CylinderIR, position: XYZ, operation: str, name: str | None
    ) -> CylinderCommand:
        """Convert the placed primitive to its native command."""
        x, y, z = position
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        ux, uy, uz = axis.unit_vector()
        half = geometry.height / 2
        return CylinderCommand(
            geometry.diameter,
            geometry.height,
            (x - half * ux, y - half * uy, z - half * uz),
            axis.value if isinstance(axis, Axis) else (ux, uy, uz),
            name,
            operation,
        )
