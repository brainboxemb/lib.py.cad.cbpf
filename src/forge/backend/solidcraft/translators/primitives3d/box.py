"""Native box translation."""

from forge.backend.solidcraft.commands.box import BoxCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.ir.box import BoxIR
from forge.ir.scalar import ScalarIR
from forge.shared.geometry.frame import XYZ


class BoxTranslator(PrimitiveTranslator[BoxIR]):
    """Own the native coordinate convention for box geometry."""

    geometry_type = BoxIR
    name = "Box"

    def translate(
        self, geometry: BoxIR, position: XYZ, operation: str, name: str | None
    ) -> BoxCommand:
        """Convert the placed primitive to its native command."""
        if any(
            isinstance(value, ScalarIR)
            for value in (geometry.length, geometry.width, geometry.height)
        ):
            return BoxCommand(
                native_scalar(geometry.length),
                native_scalar(geometry.width),
                native_scalar(geometry.height),
                None,
                name,
                operation,
                center=position,
            )
        x, y, z = position
        assert isinstance(geometry.length, (int, float))
        assert isinstance(geometry.width, (int, float))
        assert isinstance(geometry.height, (int, float))
        return BoxCommand(
            geometry.length,
            geometry.width,
            geometry.height,
            (x - geometry.length / 2, y - geometry.width / 2, z - geometry.height / 2),
            name,
            operation,
        )
