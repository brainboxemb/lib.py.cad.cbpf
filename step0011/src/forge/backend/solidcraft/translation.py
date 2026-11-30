"""Lower ordered Boolean geometry to native commands and result references."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands import (
    BoxCommand,
    CombineCommand,
    CylinderCommand,
    MoveCommand,
    SphereCommand,
)
from forge.backend.solidcraft.commands.sketch import (
    SketchCircleCommand,
    SketchCreateCommand,
    SketchFinishCommand,
    SketchRectangleCommand,
)
from forge.diagnostics import ForgeError
from forge.geometry import Axis
from forge.ir.box import BoxIR
from forge.ir.cylinder import CylinderIR
from forge.ir.model import ModelIR
from forge.ir.shape import BodyMoveIR, BooleanIR, ShapeIR
from forge.ir.sketch import Rectangle2DIR, SketchIR
from forge.ir.sphere import SphereIR

NativeCommand = (
    BoxCommand | CylinderCommand | SphereCommand | CombineCommand | MoveCommand
)


@dataclass(frozen=True)
class PlannedCommand:
    """One native command with indices of prior observed body results."""

    command: NativeCommand
    target: int | None = None
    tool: int | None = None

    def bind(self, results: list[str]) -> NativeCommand:
        """Bind native identities without predicting body names."""
        if isinstance(self.command, CombineCommand):
            assert self.target is not None and self.tool is not None
            return replace(
                self.command, target=results[self.target], tool=results[self.tool]
            )
        if self.target is not None:
            return replace(self.command, body_name=results[self.target])
        return self.command


class SolidCraftTranslator:
    """Preserve dependencies and local placements in a pure command plan."""

    def translate(self, model: ModelIR) -> list[PlannedCommand]:
        """Translate exactly one geometry root."""
        if len(model.objects) != 1 or not isinstance(model.objects[0], ShapeIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Step0011 supports exactly one geometry root.",
                "backend_translation",
            )
        return self.translate_shape(model.objects[0])

    def translate_shape(self, shape: ShapeIR) -> list[PlannedCommand]:
        """Plan the root; the final command produces the root result."""
        commands: list[PlannedCommand] = []
        self._realize(shape, (0, 0, 0), commands)
        return commands

    def translate_sketch(
        self, sketch: SketchIR
    ) -> tuple[
        SketchCreateCommand,
        tuple[SketchRectangleCommand | SketchCircleCommand, ...],
        SketchFinishCommand,
    ]:
        """Translate the authored entities in order, without native identities."""
        entities: list[SketchRectangleCommand | SketchCircleCommand] = []
        for entity in sketch.entities:
            x, y = entity.position
            if isinstance(entity, Rectangle2DIR):
                entities.append(
                    SketchRectangleCommand(
                        entity.position,
                        (x + entity.length / 2, y + entity.width / 2),
                    )
                )
            else:
                entities.append(SketchCircleCommand(entity.position, entity.diameter))
        return (
            SketchCreateCommand(sketch.name, sketch.plane.value),
            tuple(entities),
            SketchFinishCommand(),
        )

    def _realize(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
    ) -> int:
        position = _position(shape, parent)
        geometry = shape.geometry
        if isinstance(geometry, BodyMoveIR):
            source = self._realize(geometry.source, position, commands)
            commands.append(PlannedCommand(MoveCommand(geometry.offset, None), source))
            return len(commands) - 1
        if not isinstance(geometry, BooleanIR):
            geometry = shape.primitive_geometry()
            name = (
                "Box"
                if isinstance(geometry, BoxIR)
                else "Cylinder"
                if isinstance(geometry, CylinderIR)
                else "Sphere"
            )
            if commands:
                name += str(len(commands) + 1)
            commands.append(PlannedCommand(_primitive(geometry, position, "new", name)))
            return len(commands) - 1
        # A union can use its completed right subtree as the native target.
        # This preserves the authored grouping without a temporary primitive body.
        if (
            geometry.operation == "join"
            and not isinstance(geometry.left.geometry, (BooleanIR, BodyMoveIR))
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
        position = _position(shape, parent)
        geometry = shape.geometry
        if not isinstance(geometry, (BooleanIR, BodyMoveIR)):
            commands.append(
                PlannedCommand(
                    _primitive(shape.primitive_geometry(), position, operation, None),
                    target,
                )
            )
        else:
            tool = self._realize(shape, parent, commands)
            commands.append(PlannedCommand(CombineCommand(operation), target, tool))
        return len(commands) - 1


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


def _primitive(
    geometry: BoxIR | CylinderIR | SphereIR,
    position: tuple[float, float, float],
    operation: str,
    name: str | None,
) -> BoxCommand | CylinderCommand | SphereCommand:
    x, y, z = position
    if isinstance(geometry, SphereIR):
        return SphereCommand(geometry.radius, position, name, operation)
    if isinstance(geometry, CylinderIR):
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        ux, uy, uz = axis.unit_vector()
        half = geometry.height / 2
        return CylinderCommand(
            geometry.diameter,
            geometry.height,
            (x - half * ux, y - half * uy, z - half * uz),
            axis.value if isinstance(axis, Axis) else (ux, uy, uz),
            name,
            operation,
        )
    return BoxCommand(
        geometry.length,
        geometry.width,
        geometry.height,
        (
            x - geometry.length / 2,
            y - geometry.width / 2,
            z - geometry.height / 2,
        ),
        name,
        operation,
    )
