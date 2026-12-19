"""Translate editable text without predicting glyph topology."""

from cbpf.backend.solidcraft.commands.sketch import SketchTextCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.shape import Face
from cbpf.ir.sketch import SketchIR, Text2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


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


def require_text_sketch(
    sketch: SketchIR,
    message: str,
    *,
    unsupported_extent: bool = False,
    allow_independent: bool = False,
) -> None:
    """Reject unqualified text while preserving the calling operation's diagnostic."""
    if any(
        isinstance(entity, Text2DIR) for entity in sketch.entity_geometries()
    ) and (
        len(sketch.entities) != 1
        or sketch.patterns
        or not (
            isinstance(sketch.plane, Face)
            or (allow_independent and isinstance(sketch.plane, Plane))
        )
        or unsupported_extent
    ):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION", message, "backend_translation"
        )
