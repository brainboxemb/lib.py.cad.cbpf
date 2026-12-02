"""Native torus translation."""

from forge.backend.solidcraft.commands.torus import TorusCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.ir.shape import ScalarXYZ
from forge.ir.primitives3d.torus import TorusIR


class TorusTranslator(PrimitiveTranslator[TorusIR]):
    """Own the native coordinate convention for torus geometry."""

    geometry_type = TorusIR
    name = "Torus"

    def translate(
        self, geometry: TorusIR, position: ScalarXYZ, operation: str, name: str | None
    ) -> TorusCommand:
        """Convert the placed primitive to its native command."""
        return TorusCommand(
            native_scalar(geometry.major),
            native_scalar(geometry.minor),
            (
                native_scalar(position[0]),
                native_scalar(position[1]),
                native_scalar(position[2]),
            ),
            name,
            operation,
        )
