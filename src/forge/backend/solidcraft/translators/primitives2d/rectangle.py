"""Native rectangle sketch translation."""

from forge.backend.solidcraft.commands.sketch import SketchRectangleCommand
from forge.backend.solidcraft.translators.parameters import half_offset, native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.sketch import Rectangle2DIR


class RectangleTranslator(EntityTranslator[Rectangle2DIR]):
    """Own conversion of rectangle geometry in local XY coordinates."""

    geometry_type = Rectangle2DIR

    def translate(self, entity: Rectangle2DIR) -> SketchRectangleCommand:
        """Return the native command without starting or finishing a sketch."""
        x, y = entity.position
        return SketchRectangleCommand(
            (native_scalar(x), native_scalar(y)),
            (half_offset(x, entity.length), half_offset(y, entity.width)),
        )
