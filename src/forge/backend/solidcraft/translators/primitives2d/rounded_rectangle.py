"""Native rounded rectangle translation."""

from forge.backend.solidcraft.commands.sketch import SketchRoundedRectangleCommand
from forge.backend.solidcraft.translators.parameters import half_offset, native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.scalar import NegateIR, ScalarIR
from forge.ir.sketch import RoundedRectangle2DIR


class RoundedRectangleTranslator(EntityTranslator[RoundedRectangle2DIR]):
    """Translate opposite corners and associative radius."""

    geometry_type = RoundedRectangle2DIR

    def translate(self, entity: RoundedRectangle2DIR) -> SketchRoundedRectangleCommand:
        """Lower the centered rectangle to native opposite corners."""
        x, y = entity.position
        return SketchRoundedRectangleCommand(
            (
                half_offset(x, _negative(entity.length)),
                half_offset(y, _negative(entity.width)),
            ),
            (half_offset(x, entity.length), half_offset(y, entity.width)),
            native_scalar(entity.radius),
        )


def _negative(value: float | ScalarIR) -> float | ScalarIR:
    return NegateIR(value) if isinstance(value, ScalarIR) else -value
