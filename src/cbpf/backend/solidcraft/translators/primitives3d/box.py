"""Native box translation."""

from cbpf.backend.solidcraft.commands.box import BoxCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import ScalarXYZ


class BoxTranslator(PrimitiveTranslator[BoxIR]):
    """Own the native coordinate convention for box geometry."""

    geometry_type = BoxIR
    name = "Box"

    def translate(
        self, geometry: BoxIR, position: ScalarXYZ, operation: str, name: str | None
    ) -> BoxCommand:
        """Convert the placed primitive to its native command."""
        if any(
            isinstance(value, ScalarIR)
            for value in (*position, geometry.length, geometry.width, geometry.height)
        ):
            return BoxCommand(
                native_scalar(geometry.length),
                native_scalar(geometry.width),
                native_scalar(geometry.height),
                None,
                name,
                operation,
                center=(
                    native_scalar(position[0]),
                    native_scalar(position[1]),
                    native_scalar(position[2]),
                ),
            )
        x, y, z = position
        assert isinstance(x, (int, float))
        assert isinstance(y, (int, float))
        assert isinstance(z, (int, float))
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
