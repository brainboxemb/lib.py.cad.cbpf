"""Native exact ellipse translation."""

from forge.backend.solidcraft.commands.sketch import SketchEllipseCommand
from forge.backend.solidcraft.translators.parameters import half_offset, native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.scalar import scalar_value
from forge.ir.sketch import Ellipse2DIR


class EllipseTranslator(EntityTranslator[Ellipse2DIR]):
    """Choose the initial major axis while retaining scalar dependencies."""

    geometry_type = Ellipse2DIR

    def translate(self, entity: Ellipse2DIR) -> SketchEllipseCommand:
        """Lower the independent X/Y diameters to native ellipse dimensions."""
        x, y = entity.position
        cx, cy = native_scalar(x), native_scalar(y)
        if scalar_value(entity.length) > scalar_value(entity.width):
            major = (half_offset(x, entity.length), cy)
            minor = entity.width
        else:
            major = (cx, half_offset(y, entity.width))
            minor = entity.length
        return SketchEllipseCommand((cx, cy), major, half_offset(0, minor))
