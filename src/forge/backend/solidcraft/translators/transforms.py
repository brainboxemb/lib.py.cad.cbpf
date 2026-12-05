"""Plan rigid body transforms, naming and exact mirror removal."""

from forge.backend.solidcraft.commands import MoveCommand
from forge.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from forge.backend.solidcraft.commands.naming import RenameBodyCommand
from forge.backend.solidcraft.commands.rotate import RotateCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.plan import PlanContext, PlannedCommand
from forge.ir.dimensions import literal_dimension
from forge.ir.scalar import ScalarIR
from forge.ir.shape import (
    BodyMirrorIR,
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    ShapeIR,
)
from forge.shared.geometry.rotation import about_point


def plan_transform(
    shape: ShapeIR,
    geometry: BodyMirrorIR | BodyMoveIR | BodyRenameIR | BodyRotateIR,
    position: tuple[float, float, float],
    context: PlanContext,
) -> int:
    """Preserve native operation order, pivot and exact body identities."""
    if isinstance(geometry, BodyRotateIR):
        source = context.realize(geometry.source, (0, 0, 0))
        pivot = geometry.source.origin_coordinates()
        if any(isinstance(value, ScalarIR) for value in (*geometry.angles, *pivot)):
            native_pivot = (
                native_scalar(pivot[0]),
                native_scalar(pivot[1]),
                native_scalar(pivot[2]),
            )
            result = source
            axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
            for axis, angle in zip(axes, geometry.angles, strict=True):
                if angle != 0:
                    rotation = RotateCommand(
                        None,
                        axis=axis,
                        angle=native_scalar(angle, "deg"),
                        origin=native_pivot,
                    )
                    result = context.emit(PlannedCommand(rotation, result))
        else:
            x, y, z = geometry.angles
            matrix = about_point(
                (literal_dimension(x), literal_dimension(y), literal_dimension(z)),
                (
                    literal_dimension(pivot[0]),
                    literal_dimension(pivot[1]),
                    literal_dimension(pivot[2]),
                ),
            )
            result = context.emit(PlannedCommand(RotateCommand(matrix), source))
        if position != (0, 0, 0):
            result = context.emit(PlannedCommand(MoveCommand(position, None), result))
        return result
    if isinstance(geometry, BodyRenameIR):
        source = context.realize(geometry.source, position)
        if geometry.source.name == geometry.name:
            return source
        return context.emit(PlannedCommand(RenameBodyCommand(geometry.name), source))
    if isinstance(geometry, BodyMirrorIR):
        source = context.realize(geometry.source, (0, 0, 0))
        if shape.name is not None:
            # A removed body's name remains reserved by its history.
            # Rename the source before reflecting it, then create the
            # native mirror directly under the released authored name.
            temporary = context.mirror_source_name(shape.name)
            source = context.emit(PlannedCommand(RenameBodyCommand(temporary), source))
        mirrored = context.emit(
            PlannedCommand(
                MirrorCommand(geometry.plane, result_name=shape.name),
                source,
                expected_name=shape.name,
            )
        )
        context.emit(PlannedCommand(RemoveCommand(), source))
        if position != (0, 0, 0):
            return context.emit(PlannedCommand(MoveCommand(position, None), mirrored))
        return mirrored
    assert isinstance(geometry, BodyMoveIR)
    source = context.realize(geometry.source, position)
    dx, dy, dz = geometry.offset
    move = MoveCommand(
        (native_scalar(dx), native_scalar(dy), native_scalar(dz)), None
    )
    return context.emit(PlannedCommand(move, source))
