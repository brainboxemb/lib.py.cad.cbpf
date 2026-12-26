"""Plan rigid body transforms, naming and exact mirror removal."""

from cbpf.backend.solidcraft.commands import MoveCommand
from cbpf.backend.solidcraft.commands.mirror import (
    FeatureMirrorCommand,
    MirrorCommand,
    RemoveCommand,
)
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.rotate import RotateCommand
from cbpf.backend.solidcraft.pattern_sources import (
    allows_repeat_selection,
    is_empty_applied_repeat,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.plan import (
    PlanContext,
    PlannedCommand,
    planning_error,
    resolve_feature_spans,
    validate_repeat_sources,
)
from cbpf.ir.dimensions import literal_dimension
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import (
    BodyMirrorIR,
    BodyRenameIR,
    BodyRotateIR,
    FeatureMirrorIR,
    Shape3DIR,
    Translation3DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.rotation import about_point


def plan_transform(
    shape: Shape3DIR,
    geometry: (
        BodyMirrorIR | BodyRenameIR | BodyRotateIR | FeatureMirrorIR | Translation3DIR
    ),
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
            if any(
                isinstance(value, str) and len(value) > 4096 for value in native_pivot
            ):
                raise planning_error(
                    "Rotation origin expression exceeds 4096 characters."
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
    if isinstance(geometry, FeatureMirrorIR):
        if position != (0, 0, 0):
            raise planning_error(
                "Feature mirror requires an unshifted owner-local source."
            )
        selected = geometry.feature_sources()
        if not allows_repeat_selection(geometry, selected):
            raise _unsupported_feature_mirror()
        source = context.realize(geometry.source, position)
        spans, indices = resolve_feature_spans(context, source, selected)
        if not validate_repeat_sources(
            context, source, selected, spans, repeat=geometry
        ):
            raise _unsupported_feature_mirror()
        return context.emit(
            PlannedCommand(
                FeatureMirrorCommand(
                    geometry.plane,
                    indices,
                    empty_source=all(
                        is_empty_applied_repeat(node) for node in selected
                    ),
                ),
                source,
                expected_name=shape.name,
            )
        )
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
    assert isinstance(geometry, Translation3DIR)
    material = context.realize_material(geometry.source, position)
    dx, dy, dz = geometry.displacement()
    move = MoveCommand((native_scalar(dx), native_scalar(dy), native_scalar(dz)), None)
    return context.emit(PlannedCommand(move, material))


def _unsupported_feature_mirror() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Feature mirror requires supported applied feature sources.",
        "backend_translation",
    )
