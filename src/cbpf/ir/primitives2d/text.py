"""Native-independent editable sketch text intent."""

from dataclasses import dataclass, replace
from typing import Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import SketchEntityIR, validate_position
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class Text2DIR(SketchEntityIR):
    """Literal lettering with scalar capital height and baseline position."""

    text: str
    height: float | ScalarIR
    font: str
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate the bounded single-line native text contract."""
        if (
            not isinstance(self.text, str)
            or not self.text.strip()
            or len(self.text) > 1000
            or not self.text.isascii()
            or not self.text.isprintable()
            or not isinstance(self.font, str)
            or not self.font.strip()
        ):
            raise ForgeError(
                "INVALID_TEXT",
                "Expected nonblank printable ASCII text and a font family.",
                "model_definition",
            )
        height = positive_scalar_dimension(self.height, "height")
        if not 0.000001 < scalar_value(height) < 100000:
            raise ForgeError(
                "INVALID_TEXT", "Invalid capital height.", "model_definition"
            )
        object.__setattr__(self, "height", height)
        validate_position(self.position)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Retain semantic text without storing generated glyph outlines."""
        return {
            "type": "text2d",
            "text": self.text,
            "height": dimension_dict(self.height),
            "font": self.font,
            "position": [dimension_dict(value) for value in self.position],
        }
