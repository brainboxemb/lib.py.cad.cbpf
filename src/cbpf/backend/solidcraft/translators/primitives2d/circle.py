"""Native circle sketch translation."""

from cbpf.backend.solidcraft.commands.sketch import SketchCircleCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.sketch import Circle2DIR


class CircleTranslator(EntityTranslator[Circle2DIR]):
    """Own conversion of circle geometry in local XY coordinates."""

    geometry_type = Circle2DIR

    def translate(self, entity: Circle2DIR) -> SketchCircleCommand:
        """Return the native command without starting or finishing a sketch."""
        x, y = entity.position
        return SketchCircleCommand(
            (native_scalar(x), native_scalar(y)), native_scalar(entity.diameter)
        )
