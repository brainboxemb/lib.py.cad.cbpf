"""Native box translation."""

from forge.backend.solidcraft.commands.box import BoxCommand
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.shared.geometry.frame import XYZ
from forge.ir.box import BoxIR


class BoxTranslator(PrimitiveTranslator[BoxIR]):
    """Own the native coordinate convention for box geometry."""

    geometry_type = BoxIR
    name = "Box"

    def translate(
        self, geometry: BoxIR, position: XYZ, operation: str, name: str | None
    ) -> BoxCommand:
        """Convert the placed primitive to its native command."""
        x, y, z = position
        return BoxCommand(
            geometry.length,
            geometry.width,
            geometry.height,
            (x - geometry.length / 2, y - geometry.width / 2, z - geometry.height / 2),
            name,
            operation,
        )
