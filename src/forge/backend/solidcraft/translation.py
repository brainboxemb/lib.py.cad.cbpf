"""Lower ordered Boolean geometry to native commands and result references."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands import BoxCommand, CombineCommand
from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.model import ModelIR
from forge.ir.shape import ShapeIR


@dataclass(frozen=True)
class PlannedCommand:
    """One native command with indices of prior observed body results."""

    command: BoxCommand | CombineCommand
    target: int | None = None
    tool: int | None = None

    def bind(self, results: list[str]) -> BoxCommand | CombineCommand:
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
        if len(model.objects) != 1:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Step0006 supports exactly one geometry root.",
                "backend_translation",
            )
        return self.translate_shape(model.objects[0])

    def translate_shape(self, shape: ShapeIR) -> list[PlannedCommand]:
        """Plan the root; the final command produces the root result."""
        commands: list[PlannedCommand] = []
        self._realize(shape, (0, 0, 0), commands)
        return commands

    def _realize(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
    ) -> int:
        position = _position(shape, parent)
        geometry = shape.geometry
        if isinstance(geometry, BoxIR):
            name = "Box" if not commands else f"Box{len(commands) + 1}"
            commands.append(PlannedCommand(_box(geometry, position, "new", name)))
            return len(commands) - 1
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
        if isinstance(geometry, BoxIR):
            commands.append(
                PlannedCommand(_box(geometry, position, operation, None), target)
            )
        elif operation == "join" and _all_join(shape):
            target = self._apply(geometry.left, position, "join", target, commands)
            return self._apply(geometry.right, position, "join", target, commands)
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
    px, py, pz = shape.position
    return (x + px, y + py, z + pz)


def _all_join(shape: ShapeIR) -> bool:
    geometry = shape.geometry
    return isinstance(geometry, BoxIR) or (
        geometry.operation == "join"
        and _all_join(geometry.left)
        and _all_join(geometry.right)
    )


def _box(
    geometry: BoxIR,
    position: tuple[float, float, float],
    operation: str,
    name: str | None,
) -> BoxCommand:
    x, y, z = position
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
