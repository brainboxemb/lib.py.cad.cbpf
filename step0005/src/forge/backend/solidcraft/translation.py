"""Lower an ordered primitive union to SolidCraft box operations."""

from forge.backend.solidcraft.commands import BoxCommand
from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.model import ModelIR
from forge.ir.shape import ShapeIR


class SolidCraftTranslator:
    """Map placed primitive leaves to new/join operations, without native handles."""

    def translate(self, model: ModelIR) -> list[BoxCommand]:
        """Translate one model root before starting native execution."""
        if len(model.objects) != 1:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Step0005 supports exactly one geometry root.",
                "backend_translation",
            )
        return self.translate_shape(model.objects[0])

    def translate_shape(self, shape: ShapeIR) -> list[BoxCommand]:
        """Traverse the composite; leave additive targets unbound."""
        commands: list[BoxCommand] = []
        self._append(shape, (0, 0, 0), commands)
        return commands

    def _append(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[BoxCommand],
    ) -> None:
        if not isinstance(shape, ShapeIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Expected a typed ShapeIR.",
                "backend_translation",
            )
        x, y, z = parent
        px, py, pz = shape.position
        position = (x + px, y + py, z + pz)
        geometry = shape.geometry
        if isinstance(geometry, BoxIR):
            x, y, z = position
            commands.append(
                BoxCommand(
                    geometry.length,
                    geometry.width,
                    geometry.height,
                    (
                        x - geometry.length / 2,
                        y - geometry.width / 2,
                        z - geometry.height / 2,
                    ),
                    None if commands else "Box",
                    "join" if commands else "new",
                )
            )
        else:
            self._append(geometry.left, position, commands)
            self._append(geometry.right, position, commands)
