"""Plan receiver-preserving modifiers and their exact native provenance."""

from collections.abc import Callable

from cbpf.backend.solidcraft.commands import CombineCommand, MoveCommand
from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand
from cbpf.backend.solidcraft.commands.mirror import FeatureMirrorCommand
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.rotate import RotateCommand
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.named_edges import plan_named_edges, plan_named_member
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.plan import (
    JoinEdgePlan,
    PlanContext,
    PlannedCommand,
    planning_error,
)
from cbpf.backend.solidcraft.translators.plastic import translate_plastic
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.scalar import add_scalar
from cbpf.ir.shape import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    DraftIR,
    EdgeModifierIR,
    Face,
    HoleIR,
    HoleThreadIR,
    PlasticIR,
    ShapeIR,
    ShellIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane
from cbpf.shared.geometry.plane import standard_frame
from cbpf.shared.geometry.rotation import Matrix4


def plan_modifier(
    shape: ShapeIR,
    geometry: PlasticIR | HoleIR | ShellIR | DraftIR | EdgeModifierIR,
    position: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
) -> int:
    """Emit the existing modifier command with all exact receiver metadata."""
    if isinstance(geometry, PlasticIR):
        if position != (0, 0, 0):
            raise planning_error("Plastic features require an unshifted receiver.")
        source = context.realize(geometry.source, position)
        return context.emit(
            PlannedCommand(
                translate_plastic(geometry, geometry.position),
                source,
                expected_name=shape.name,
                plastic_face=geometry.face,
            )
        )
    if isinstance(geometry, HoleIR):
        if geometry.face is not None and position != (0, 0, 0):
            raise planning_error("Attached holes require an unshifted receiver.")
        source = context.realize(geometry.source, position)
        x, y, z = geometry.entry
        px, py, pz = position
        return context.emit(
            PlannedCommand(
                HoleCommand(
                    (
                        native_scalar(add_scalar(x, px)),
                        native_scalar(add_scalar(y, py)),
                        native_scalar(add_scalar(z, pz)),
                    ),
                    geometry.direction,
                    None
                    if geometry.diameter is None
                    else native_scalar(geometry.diameter),
                    None
                    if isinstance(geometry.depth, Depth)
                    else native_scalar(geometry.depth),
                    options=_hole_options(geometry),
                ),
                source,
                expected_name=shape.name,
                hole_face=geometry.face,
            )
        )
    if isinstance(geometry, DraftIR):
        if position != (0, 0, 0):
            raise planning_error("Draft requires an unshifted receiver operation.")
        source = context.realize(geometry.source, position)
        plane = geometry.neutral_plane
        base = plane if isinstance(plane, Plane) else plane.base
        names = tuple(face for face in geometry.faces if isinstance(face, str))
        picks = (
            plan_named_edges(
                geometry.source, Edges.from_profile(*names), position, translate
            )
            if names
            else ()
        )
        return context.emit(
            PlannedCommand(
                DraftCommand(
                    native_scalar(geometry.angle_deg, "deg"),
                    tuple(
                        face if isinstance(face, str) else Face(geometry.source, face)
                        for face in geometry.faces
                    ),
                    geometry.neutral_plane,
                    geometry.pull or standard_frame(base).z,
                ),
                source,
                expected_name=shape.name,
                named_picks=picks,
                named_source=source if picks else None,
            )
        )
    if isinstance(geometry, ShellIR):
        source = context.realize(geometry.source, position)
        return context.emit(
            PlannedCommand(
                ShellCommand(
                    native_scalar(geometry.thickness),
                    tuple(Face(geometry.source, face) for face in geometry.open_faces),
                ),
                source,
                expected_name=shape.name,
                shell=geometry,
            )
        )
    assert isinstance(geometry, EdgeModifierIR)
    if geometry.flip:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Chamfer flip is not qualified on SolidCraft 0.50.0 (#184).",
            "backend_translation",
        )
    members = geometry.edges.constituents()
    if geometry.edges.kind == "union" and any(
        member.kind == "points" for member in members
    ):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Compose semantic edge selections, not fixed point picks.",
            "backend_translation",
        )
    named_members = tuple(
        plan_named_member(geometry.source, member, position, translate)
        for member in members
    )
    groups = tuple(group for group, _ in named_members)
    picks = tuple(dict.fromkeys(pick for group in groups for pick in group))
    source = context.realize(geometry.source, position)
    provenance, transforms = _named_origin(context, source) if picks else (None, ())
    return context.emit(
        PlannedCommand(
            EdgeModifierCommand(
                native_scalar(geometry.size),
                geometry.edges,
                kind=geometry.kind,
                distance2=(
                    None
                    if geometry.distance2 is None
                    else native_scalar(geometry.distance2)
                ),
                flip=geometry.flip,
                tangent_chain=geometry.tangent_chain,
                name=shape.operation_name,
            ),
            source,
            expected_name=shape.name,
            named_picks=picks,
            named_groups=groups,
            operation_sources=tuple(
                _operation_source(context, source, str(member.names[0]))
                if member.kind == "operation"
                else None
                for member in members
            ),
            face_pairs=tuple(
                _face_pair(context, source, member.names, operations)
                if operations
                else None
                for member, (_, operations) in zip(members, named_members, strict=True)
            ),
            named_source=provenance,
            named_transforms=transforms,
            edge_owner=geometry.source,
            join_edges=(
                tuple(
                    _join_edge_plan(context, source, geometry.source, member)
                    if member.kind == "join_between"
                    else None
                    for member in members
                )
                if any(member.kind == "join_between" for member in members)
                else ()
            ),
        )
    )


def _join_edge_plan(
    context: PlanContext, source: int, owner: ShapeIR, selection: Edges
) -> JoinEdgePlan:
    """Map the authored join ordinal to independently realized native bodies."""
    selected = owner.join_edge_index(selection)
    joins: list[int] = []
    for _ in owner.join_operands()[1:]:
        step = context.step(source)
        if (
            not isinstance(step.command, CombineCommand)
            or step.command.operation != "join"
            or not isinstance(step.target, int)
            or step.tool is None
        ):
            raise _named_history_error(
                "Join edge provenance requires separately realized join operands."
            )
        joins.append(source)
        source = step.target
    joins.reverse()
    return JoinEdgePlan(tuple(joins), joins[selected], selection.faces)


def _operation_source(context: PlanContext, source: int, name: str) -> int:
    """Bind the exact earlier operation on this receiver's command history."""
    matches: list[int] = []
    while True:
        step = context.step(source)
        command = step.command
        if (isinstance(command, EdgeModifierCommand) and command.name == name) or (
            (
                isinstance(command, HoleCommand)
                or (
                    isinstance(command, ExtrudeCommand)
                    and command.operation == "cut"
                    and step.extrusion is not None
                    and step.target is not None
                    and step.tool is None
                )
            )
            and step.named_feature == name
            and not step.feature_suppressed
        ):
            matches.append(source)
        if (
            not isinstance(
                command,
                (
                    EdgeModifierCommand,
                    HoleCommand,
                    MoveCommand,
                    RotateCommand,
                    RenameBodyCommand,
                ),
            )
            and getattr(command, "operation", None) != "cut"
            and not (isinstance(command, PatternCommand) and command.feature_sources)
            and not isinstance(command, FeatureMirrorCommand)
        ):
            break
        if not isinstance(step.target, int):
            break
        source = step.target
    if len(matches) != 1:
        raise _named_history_error("Expected one exact named operation on receiver.")
    return matches[0]


def _face_pair(
    context: PlanContext,
    source: int,
    names: tuple[object, ...],
    operations: tuple[str, ...],
) -> tuple[int | str, int | str]:
    """Bind operation operands to prior command indices and keep profile names."""
    first, second = names
    if not isinstance(first, str) or not isinstance(second, str):
        raise _named_history_error("Expected exact face provenance names.")
    return (
        _operation_source(context, source, first) if first in operations else first,
        _operation_source(context, source, second) if second in operations else second,
    )


def _named_origin(context: PlanContext, source: int) -> tuple[int, tuple[Matrix4, ...]]:
    """Trace exact target history and retain only supported rigid transforms."""
    transforms: list[Matrix4] = []
    while True:
        step = context.step(source)
        command = step.command
        if (
            step.extrusion is not None or step.revolution is not None
        ) and step.target is None:
            return source, tuple(reversed(transforms))
        if isinstance(command, MoveCommand):
            x, y, z = command.offset
            if not all(isinstance(value, (int, float)) for value in (x, y, z)):
                raise _named_history_error("Symbolic body moves are not qualified.")
            assert isinstance(x, (int, float))
            assert isinstance(y, (int, float))
            assert isinstance(z, (int, float))
            transforms.append(((1, 0, 0, x), (0, 1, 0, y), (0, 0, 1, z), (0, 0, 0, 1)))
        elif isinstance(command, RotateCommand):
            if command.matrix is None:
                raise _named_history_error("Symbolic body rotations are not qualified.")
            transforms.append(command.matrix)
        elif (
            not isinstance(
                command, (EdgeModifierCommand, HoleCommand, RenameBodyCommand)
            )
            and (getattr(command, "operation", None) != "cut")
            and not (isinstance(command, PatternCommand) and command.feature_sources)
        ):
            raise _named_history_error("Unsupported named material history.")
        if not isinstance(step.target, int):
            raise _named_history_error("Missing observed extrusion source.")
        source = step.target


def _named_history_error(message: str) -> ForgeError:
    return ForgeError("BACKEND_UNSUPPORTED_OPERATION", message, "backend_translation")


def _hole_options(geometry: HoleIR) -> tuple[tuple[str, object], ...]:
    options = geometry.options
    params: dict[str, object] = {}
    if isinstance(options, CounterboreIR):
        params.update(
            type="counterbore",
            cb_diameter=native_scalar(options.diameter),
            cb_depth=native_scalar(options.depth),
        )
    elif isinstance(options, CountersinkIR):
        params.update(
            type="countersink",
            cs_diameter=native_scalar(options.diameter),
            cs_angle=native_scalar(options.angle, "deg"),
        )
    elif isinstance(options, HoleThreadIR):
        params.update(thread=options.thread, hand=options.hand, modeled=options.modeled)
        if options.depth is not None:
            params["thread_depth"] = native_scalar(options.depth)
        if options.ease_out is not None:
            params["ease_out"] = (
                options.ease_out
                if isinstance(options.ease_out, str)
                else native_scalar(options.ease_out)
            )
    if geometry.tip_angle_deg is not None:
        params["tip_angle"] = native_scalar(geometry.tip_angle_deg, "deg")
    return tuple(params.items())
