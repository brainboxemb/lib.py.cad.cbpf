"""Translate neutral model intent into native SolidCraft command objects."""

from forge.backend.solidcraft.commands import BoxCommand, Command
from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.model import ModelIR
from forge.ir.shape import ShapeIR


class SolidCraftTranslator:
    """Map neutral model and shape contracts to native CAD operations."""

    def translate(self, model: ModelIR) -> list[Command]:
        """Translate a model without starting a runtime.

        Step0002 supports exactly one geometry object.

        Raises:
            ForgeError: The model exceeds the supported step scope.
        """
        if len(model.objects) != 1:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Step0002 supports exactly one geometry object.",
                "backend_translation",
            )
        return self.translate_shape(model.objects[0])

    def translate_shape(self, shape: ShapeIR) -> list[Command]:
        """Convert one geometry object into native command objects.

        Raises:
            ForgeError: This backend does not support the IR type.
        """
        if isinstance(shape, BoxIR):
            return [
                BoxCommand(
                    length=shape.length,
                    width=shape.width,
                    height=shape.height,
                    corner=(-shape.length / 2, -shape.width / 2, -shape.height / 2),
                    body_name="Box",
                )
            ]
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            f"Unsupported SolidCraft geometry: {type(shape).__name__}.",
            "backend_translation",
        )
