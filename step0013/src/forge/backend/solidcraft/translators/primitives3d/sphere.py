"""Native sphere translation."""

from forge.backend.solidcraft.commands.sphere import SphereCommand
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.shared.geometry.frame import XYZ
from forge.ir.sphere import SphereIR


class SphereTranslator(PrimitiveTranslator[SphereIR]):
    """Own the native coordinate convention for sphere geometry."""

    geometry_type = SphereIR
    name = "Sphere"

    def translate(
        self, geometry: SphereIR, position: XYZ, operation: str, name: str | None
    ) -> SphereCommand:
        """Convert the placed primitive to its native command."""
        return SphereCommand(geometry.radius, position, name, operation)
