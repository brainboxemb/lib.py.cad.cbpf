"""Plan ordered solid Booleans and body moves without executing CAD."""

from dataclasses import dataclass
from typing import Any

from forge.backend.solidcraft.commands import CombineCommand, Command, MoveCommand
from forge.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from forge.backend.solidcraft.translators.extrude import ExtrudePlan, ExtrudeTranslator
from forge.backend.solidcraft.translators.primitives3d.box import BoxTranslator
from forge.backend.solidcraft.translators.primitives3d.cylinder import (
    CylinderTranslator,
)
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.shape import BodyMirrorIR, BodyMoveIR, BooleanIR, ShapeIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class PlannedCommand:
    """One native command with indices of prior observed body results."""

    command: Command
    target: int | None = None
    tool: int | None = None
    extrusion: ExtrudePlan | None = None

    def bind(self, results: list[str]) -> Command:
        """Resolve dependency indices against preceding observed body results.

        Args:
            results: Actual native body identities in command order.

        Returns:
            The command with its required native inputs bound.
        """
        target = results[self.target] if self.target is not None else None
        tool = results[self.tool] if self.tool is not None else None
        return self.command.bind(target, tool)


class ShapeTranslator:
    """Preserve dependencies and local placements in a pure command plan."""

    def __init__(self) -> None:
        """Install supported 3D primitive translators for this instance."""
        translators: list[PrimitiveTranslator[Any]] = [
            BoxTranslator(),
            CylinderTranslator(),
            SphereTranslator(),
        ]
        self._extrude = ExtrudeTranslator()
        self._translators = {item.geometry_type: item for item in translators}

    def translate(self, model: ModelIR) -> list[PlannedCommand]:
        """Plan independent solid roots in declaration order."""
        return self.plan_model(model)[0]

    def plan_model(
        self, model: ModelIR
    ) -> tuple[list[PlannedCommand], tuple[int, ...]]:
        """Return ordered commands and the final result index of each root."""
        commands: list[PlannedCommand] = []
        roots: list[int] = []
        if not model.objects:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Expected at least one solid root.",
                "backend_translation",
            )
        for obj in model.objects:
            if not isinstance(obj, ShapeIR):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Mixed or multiple planar roots are not supported.",
                    "backend_translation",
                )
            roots.append(self._realize(obj, (0, 0, 0), commands))
        return commands, tuple(roots)

    def translate_shape(self, shape: ShapeIR) -> list[PlannedCommand]:
        """Plan one root, including any source cleanup operations."""
        commands: list[PlannedCommand] = []
        self._realize(shape, (0, 0, 0), commands)
        return commands

    def _realize(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
    ) -> int:
        """Append a subtree's commands and return its final result index.

        The parent offset is accumulated once. Composite moves are native
        operations on an already realized body, not flattened transforms.
        """
        position = _position(shape, parent)
        geometry = shape.geometry
        if isinstance(geometry, BodyMirrorIR):
            source = self._realize(geometry.source, (0, 0, 0), commands)
            commands.append(PlannedCommand(MirrorCommand(geometry.plane), source))
            mirrored = len(commands) - 1
            commands.append(PlannedCommand(RemoveCommand(), source))
            if position != (0, 0, 0):
                commands.append(PlannedCommand(MoveCommand(position, None), mirrored))
                return len(commands) - 1
            return mirrored
        if isinstance(geometry, BodyMoveIR):
            source = self._realize(geometry.source, position, commands)
            commands.append(PlannedCommand(MoveCommand(geometry.offset, None), source))
            return len(commands) - 1
        if isinstance(geometry, ExtrudeIR):
            extrusion = self._extrude.translate(geometry, f"Profile{len(commands) + 1}")
            commands.append(PlannedCommand(extrusion.command, extrusion=extrusion))
            if position != (0, 0, 0):
                commands.append(
                    PlannedCommand(MoveCommand(position, None), len(commands) - 1)
                )
            return len(commands) - 1
        if not isinstance(geometry, BooleanIR):
            geometry = shape.primitive_geometry()
            translator = self._primitive_translator(geometry)
            name = translator.name
            if commands:
                name += str(len(commands) + 1)
            commands.append(
                PlannedCommand(translator.translate(geometry, position, "new", name))
            )
            return len(commands) - 1
        # A union can use its completed right subtree as the native target.
        # This preserves the authored grouping without a temporary primitive body.
        if (
            geometry.operation == "join"
            and not isinstance(
                geometry.left.geometry, (BooleanIR, BodyMoveIR, BodyMirrorIR, ExtrudeIR)
            )
            and isinstance(geometry.right.geometry, BooleanIR)
        ):
            right = self._realize(geometry.right, position, commands)
            return self._apply(geometry.left, position, "join", right, commands)
        left = self._realize(geometry.left, position, commands)
        return self._apply(geometry.right, position, geometry.operation, left, commands)

    def _apply(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        operation: str,
        target: int,
        commands: list[PlannedCommand],
    ) -> int:
        """Apply a primitive directly or realize a composite tool then combine.

        The returned index identifies the operation's observed result.
        """
        position = _position(shape, parent)
        geometry = shape.geometry
        if not isinstance(geometry, (BooleanIR, BodyMoveIR, BodyMirrorIR, ExtrudeIR)):
            primitive = shape.primitive_geometry()
            translator = self._primitive_translator(primitive)
            commands.append(
                PlannedCommand(
                    translator.translate(primitive, position, operation, None),
                    target,
                )
            )
        else:
            tool = self._realize(shape, parent, commands)
            commands.append(PlannedCommand(CombineCommand(operation), target, tool))
        return len(commands) - 1

    def _primitive_translator(self, geometry: object) -> PrimitiveTranslator[Any]:
        """Select a registered translator or fail before executing commands."""
        translator = self._translators.get(type(geometry))
        if translator is None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"No solid translator for {type(geometry).__name__}.",
                "backend_translation",
            )
        return translator


def _position(
    shape: ShapeIR, parent: tuple[float, float, float]
) -> tuple[float, float, float]:
    if not isinstance(shape, ShapeIR):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Expected a typed ShapeIR.",
            "backend_translation",
        )
    x, y, z = parent
    px, py, pz = shape.center_position()
    return (x + px, y + py, z + pz)
