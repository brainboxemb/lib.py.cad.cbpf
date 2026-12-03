"""Translate editable text without predicting glyph topology."""

from forge.backend.solidcraft.commands.sketch import SketchTextCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.sketch import Text2DIR


class TextTranslator(EntityTranslator[Text2DIR]):
    """Emit the native text operation with scalar dimensions intact."""

    geometry_type = Text2DIR

    def translate(self, entity: Text2DIR) -> SketchTextCommand:
        """Preserve text, font, capital height and baseline coordinates."""
        x, y = entity.position
        return SketchTextCommand(
            entity.text,
            native_scalar(entity.height),
            entity.font,
            (native_scalar(x), native_scalar(y)),
        )
