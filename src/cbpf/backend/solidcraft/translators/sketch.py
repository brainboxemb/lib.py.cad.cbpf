"""Compose native commands for a standalone sketch."""

from dataclasses import replace
from typing import Any

from cbpf.backend.solidcraft.commands import Command
from cbpf.backend.solidcraft.commands.sketch import (
    SketchArcCommand,
    SketchCircleCommand,
    SketchCreateCommand,
    SketchFinishCommand,
    SketchPolylineCommand,
    SketchTangentArcCommand,
)
from cbpf.backend.solidcraft.faces import NativeFace
from cbpf.backend.solidcraft.translators.datum import CardinalDatumPlan
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.circle import CircleTranslator
from cbpf.backend.solidcraft.translators.primitives2d.contour import (
    ContourTranslator,
)
from cbpf.backend.solidcraft.translators.primitives2d.ellipse import EllipseTranslator
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.backend.solidcraft.translators.primitives2d.rectangle import (
    RectangleTranslator,
)
from cbpf.backend.solidcraft.translators.primitives2d.regular_polygon import (
    RegularPolygonTranslator,
)
from cbpf.backend.solidcraft.translators.primitives2d.rounded_rectangle import (
    RoundedRectangleTranslator,
)
from cbpf.backend.solidcraft.translators.primitives2d.slot import (
    CurvedSlotTranslator,
    StraightSlotTranslator,
)
from cbpf.backend.solidcraft.translators.primitives2d.text import (
    TextTranslator,
    require_text_sketch,
)
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR, TangentArcSegmentIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import Face, Reference
from cbpf.ir.sketch import ArcThroughSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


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
        *,
        allow_independent_text: bool = False,
    ) -> list[Command]:
        """Create, populate and finish a sketch without executing CAD.

        Args:
            sketch: The immutable sketch owner and its local entities.
            face: Observed native support for an attached face sketch.
            datum: Qualified associative datum frame, when present.
            allow_independent_text: Permit text on a standard extrusion plane.

        Returns:
            Ordered native commands, with one create and one finish.

        Raises:
            ForgeError: An entity has no supported native translator.
        """
        require_text_sketch(
            sketch,
            "Text requires one entity in a supported text sketch.",
            allow_independent=allow_independent_text,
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
        elif isinstance(sketch.plane, ConstructionPlaneIR):
            create = SketchCreateCommand(sketch.name, sketch.plane)
        elif isinstance(sketch.plane, Plane) and (
            sketch.plane is Plane.XZ
            or sketch.offset != 0
            or sketch.origin is not None
            or sketch.rotation is not None
        ):
            # Native XZ has the opposite vertical axis; use the authored basis.
            frame = sketch.standard_basis()
            create = SketchCreateCommand(
                sketch.name,
                {
                    "origin": [
                        native_scalar(value) for value in sketch.standard_origin()
                    ],
                    "x_dir": list(frame.x),
                    "y_dir": list(frame.y),
                },
                frame="component",
            )
        else:
            create = SketchCreateCommand(sketch.name, sketch.plane.value)
        commands: list[Command] = [create]
        if sketch.open_chain is not None:
            commands.extend(_translate_open_chain(sketch.open_chain))
        for entity in sketch.entity_geometries():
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
        if sketch.dimensions is not None:
            commands = [
                replace(command, infer=False, connect=False)
                if isinstance(command, SketchPolylineCommand)
                else replace(command, connect=False)
                if isinstance(command, (SketchArcCommand, SketchCircleCommand))
                else command
                for command in commands
            ]
        commands.extend(translate_pattern(pattern) for pattern in sketch.patterns)
        commands.append(SketchFinishCommand())
        return commands


def _translate_open_chain(chain: OpenChainIR) -> list[Command]:
    commands: list[Command] = []
    for i, segment in enumerate(chain.segments):
        start, end = chain.points[i : i + 2]
        if isinstance(segment, TangentArcSegmentIR):
            commands.append(
                SketchTangentArcCommand(
                    chain.segments[i - 1].name,
                    (scalar_value(end[0]), scalar_value(end[1])),
                    segment.name,
                )
            )
        elif isinstance(segment, ArcThroughSegmentIR):
            commands.append(
                SketchArcCommand(
                    (native_scalar(start[0]), native_scalar(start[1])),
                    (native_scalar(end[0]), native_scalar(end[1])),
                    (
                        native_scalar(segment.through[0]),
                        native_scalar(segment.through[1]),
                    ),
                    segment.name,
                    continuation=bool(commands),
                )
            )
        else:
            points = tuple(
                (native_scalar(p[0]), native_scalar(p[1])) for p in (start, end)
            )
            commands.append(
                SketchPolylineCommand(
                    points,
                    (segment.name,),
                    closed=False,
                    continuation=bool(commands),
                    connect=True,
                )
            )
    return commands
