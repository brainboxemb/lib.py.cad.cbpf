"""Native cone and frustum translation."""

from cbpf.backend.solidcraft.commands.cone import ConeCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from cbpf.ir.primitives3d.cone import ConeIR
from cbpf.ir.scalar import add_scalar, scale_scalar
from cbpf.ir.shape import ScalarXYZ
from cbpf.shared.geometry import Axis


class ConeTranslator(PrimitiveTranslator[ConeIR]):
    """Convert the exact oriented bounds center to a native cone base."""

    geometry_type = ConeIR
    name = "Cone"

    def translate(
        self, geometry: ConeIR, position: ScalarXYZ, operation: str, name: str | None
    ) -> ConeCommand:
        """Preserve native dimensions and symbolic base coordinates."""
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        x, y, z = position
        mx, my, mz = geometry.bounds_midpoint()
        return ConeCommand(
            native_scalar(geometry.diameter),
            native_scalar(geometry.height),
            native_scalar(geometry.top_diameter),
            (
                native_scalar(add_scalar(x, scale_scalar(mx, -1))),
                native_scalar(add_scalar(y, scale_scalar(my, -1))),
                native_scalar(add_scalar(z, scale_scalar(mz, -1))),
            ),
            axis.value if isinstance(axis, Axis) else axis.unit_vector(),
            name,
            operation,
        )
