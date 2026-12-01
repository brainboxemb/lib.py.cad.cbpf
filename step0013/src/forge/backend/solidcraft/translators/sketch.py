"""Compose native commands for a standalone sketch."""

from typing import Any

from forge.backend.solidcraft.commands import Command
from forge.backend.solidcraft.commands.sketch import (
    SketchCreateCommand,
    SketchFinishCommand,
)
from forge.backend.solidcraft.translators.primitives2d.circle import CircleTranslator
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.backend.solidcraft.translators.primitives2d.rectangle import (
    RectangleTranslator,
)
from forge.shared.diagnostics import ForgeError
from forge.ir.sketch import SketchIR


class SketchTranslator:
    """Preserve the sketch lifecycle and authored entity ordering."""

    def __init__(self) -> None:
        """Install the supported 2D translators for this instance."""
        translators: list[EntityTranslator[Any]] = [
            RectangleTranslator(),
            CircleTranslator(),
        ]
        self._translators = {item.geometry_type: item for item in translators}

    def translate(self, sketch: SketchIR) -> list[Command]:
        """Create, populate and finish a sketch without executing CAD.

        Args:
            sketch: The immutable sketch owner and its local entities.

        Returns:
            Ordered native commands, with one create and one finish.

        Raises:
            ForgeError: An entity has no supported native translator.
        """
        commands: list[Command] = [SketchCreateCommand(sketch.name, sketch.plane.value)]
        for entity in sketch.entities:
            translator = self._translators.get(type(entity))
            if translator is None:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    f"No sketch translator for {type(entity).__name__}.",
                    "backend_translation",
                )
            commands.append(translator.translate(entity))
        commands.append(SketchFinishCommand())
        return commands
