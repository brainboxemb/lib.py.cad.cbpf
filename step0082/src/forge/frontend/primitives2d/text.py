"""Editable native sketch lettering."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives2d.shape import Shape2D
from forge.frontend.sketch import active_sketch
from forge.ir.sketch import Text2DIR
from forge.shared.diagnostics import ForgeError


class Text2D(Shape2D):
    """Author text in an explicit face sketch for engraving or raised letters."""

    def __init__(
        self, text: str, *, height: Scalar = 6.0, font: str = "DejaVu Sans Bold"
    ) -> None:
        """Register literal text, capital height in mm and explicit font."""
        if active_sketch() is None:
            raise ForgeError(
                "INVALID_TEXT",
                "Text2D requires an explicit Sketch; standalone extrusion is deferred.",
                "model_definition",
            )
        super().__init__(Text2DIR(text, dimension_value(height), font))
