"""Native sphere translation."""

from forge.backend.solidcraft.commands.sphere import SphereCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.ir.shape import ScalarXYZ
from forge.ir.primitives3d.sphere import SphereIR


class SphereTranslator(PrimitiveTranslator[SphereIR]):
    """Own the native coordinate convention for sphere geometry."""

    geometry_type = SphereIR
    name = "Sphere"

    def translate(
        self, geometry: SphereIR, position: ScalarXYZ, operation: str, name: str | None
    ) -> SphereCommand:
        """Convert the placed primitive to its native command."""
        return SphereCommand(
            native_scalar(geometry.radius),
            (
                native_scalar(position[0]),
                native_scalar(position[1]),
                native_scalar(position[2]),
            ),
            name,
            operation,
        )
