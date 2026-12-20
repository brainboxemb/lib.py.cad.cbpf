"""Editable sketch lettering."""

from cbpf.frontend.construction.primitives2d import text_entity
from cbpf.frontend.construction.sketch import active_sketch
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape2d import Shape2D
from cbpf.shared.diagnostics import ForgeError


class Text2D(Shape2D):
    """Author editable text in an explicit sketch for extruded lettering."""

    def __init__(
        self, text: str, *, height: Scalar = 6.0, font: str = "DejaVu Sans Bold"
    ) -> None:
        """Register literal text, capital height in mm and explicit font."""
        if active_sketch() is None:
            raise ForgeError(
                "INVALID_TEXT",
                "Text2D requires an explicit Sketch.",
                "model_definition",
            )
        super().__init__(text_entity(text, height, font))
