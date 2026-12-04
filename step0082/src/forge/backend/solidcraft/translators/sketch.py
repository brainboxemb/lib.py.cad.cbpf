"""Compose native commands for a standalone sketch."""

from typing import Any

from forge.backend.solidcraft.commands import Command
from forge.backend.solidcraft.commands.sketch import (
    SketchCreateCommand,
    SketchFinishCommand,
)
from forge.backend.solidcraft.faces import NativeFace
from forge.backend.solidcraft.translators.datum import CardinalDatumPlan
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.circle import CircleTranslator
from forge.backend.solidcraft.translators.primitives2d.contour import (
    ContourTranslator,
)
from forge.backend.solidcraft.translators.primitives2d.ellipse import EllipseTranslator
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.backend.solidcraft.translators.primitives2d.rectangle import (
    RectangleTranslator,
)
from forge.backend.solidcraft.translators.primitives2d.regular_polygon import (
    RegularPolygonTranslator,
)
from forge.backend.solidcraft.translators.primitives2d.rounded_rectangle import (
    RoundedRectangleTranslator,
)
from forge.backend.solidcraft.translators.primitives2d.slot import (
    CurvedSlotTranslator,
    StraightSlotTranslator,
)
from forge.backend.solidcraft.translators.primitives2d.text import TextTranslator
from forge.backend.solidcraft.translators.sketch_pattern import translate_pattern
from forge.ir.scalar import scale_scalar
from forge.ir.shape import Face, Reference
from forge.ir.sketch import SketchIR, Text2DIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.plane import Plane, standard_frame


class SketchTranslator:
    """Preserve the sketch lifecycle and authored entity ordering."""

    def __init__(self) -> None:
        """Install the supported 2D translators for this instance."""
        translators: list[EntityTranslator[Any]] = [
            RectangleTranslator(),
            CircleTranslator(),
            ContourTranslator(),
            RoundedRectangleTranslator(),
            EllipseTranslator(),
            RegularPolygonTranslator(),
            StraightSlotTranslator(),
            CurvedSlotTranslator(),
            TextTranslator(),
        ]
        self._translators = {item.geometry_type: item for item in translators}

    def translate(
        self,
        sketch: SketchIR,
        face: NativeFace | None = None,
        datum: CardinalDatumPlan | None = None,
    ) -> list[Command]:
        """Create, populate and finish a sketch without executing CAD.

        Args:
            sketch: The immutable sketch owner and its local entities.
            face: Observed native support for an attached face sketch.
            datum: Qualified associative datum frame, when present.

        Returns:
            Ordered native commands, with one create and one finish.

        Raises:
            ForgeError: An entity has no supported native translator.
        """
        if any(isinstance(entity, Text2DIR) for entity in sketch.entities) and (
            len(sketch.entities) != 1
            or sketch.patterns
            or not isinstance(sketch.plane, Face)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Text requires one entity in an attached face sketch.",
                "backend_translation",
            )
        if datum is not None and face is None:
            create = datum.sketch_command(sketch.name)
        elif isinstance(sketch.plane, Face) or datum is not None:
            if face is None:
                raise ForgeError(
                    "UNBOUND_FACE",
                    "Resolve the native support first.",
                    "backend_translation",
                )
            create = SketchCreateCommand(
                sketch.name,
                {"face": list(face.point), "body": face.body, "index": face.index},
                project_edges=False,
            )
        elif isinstance(sketch.plane, Reference):
            if sketch.plane.is_extrusion_datum:
                raise ForgeError(
                    "UNBOUND_DATUM",
                    "Plan the associative extrusion datum before sketch translation.",
                    "backend_translation",
                )
            frame = sketch.plane.frame()
            create = SketchCreateCommand(
                sketch.name,
                {
                    "origin": list(frame.point),
                    "x_dir": list(frame.x),
                    "y_dir": list(frame.y),
                },
                frame="component",
            )
        elif sketch.plane is Plane.XZ or (
            isinstance(sketch.plane, Plane) and sketch.offset != 0
        ):
            # Native XZ has the opposite vertical axis; use the neutral frame.
            frame = standard_frame(sketch.plane)
            create = SketchCreateCommand(
                sketch.name,
                {
                    "origin": [
                        native_scalar(scale_scalar(sketch.offset, value))
                        for value in frame.z
                    ],
                    "x_dir": list(frame.x),
                    "y_dir": list(frame.y),
                },
                frame="component",
            )
        else:
            create = SketchCreateCommand(sketch.name, sketch.plane.value)
        commands: list[Command] = [create]
        for entity in sketch.entities:
            translator = self._translators.get(type(entity))
            if translator is None:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    f"No sketch translator for {type(entity).__name__}.",
                    "backend_translation",
                )
            entity_commands = translator.translate(entity)
            if isinstance(entity_commands, tuple):
                commands.extend(entity_commands)
            else:
                commands.append(entity_commands)
        commands.extend(translate_pattern(pattern) for pattern in sketch.patterns)
        commands.append(SketchFinishCommand())
        return commands
