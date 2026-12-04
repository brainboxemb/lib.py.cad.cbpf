"""Native circle sketch translation."""

from forge.backend.solidcraft.commands.sketch import SketchCircleCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.sketch import Circle2DIR


class CircleTranslator(EntityTranslator[Circle2DIR]):
    """Own conversion of circle geometry in local XY coordinates."""

    geometry_type = Circle2DIR

    def translate(self, entity: Circle2DIR) -> SketchCircleCommand:
        """Return the native command without starting or finishing a sketch."""
        x, y = entity.position
        return SketchCircleCommand(
            (native_scalar(x), native_scalar(y)), native_scalar(entity.diameter)
        )
