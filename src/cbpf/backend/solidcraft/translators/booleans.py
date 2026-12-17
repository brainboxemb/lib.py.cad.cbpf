"""Plan exact Boolean receivers, direct native tools and qualified combines."""

from collections.abc import Callable
from dataclasses import replace

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.loft import translate_loft
from cbpf.backend.solidcraft.translators.patterns import emit_pattern
from cbpf.backend.solidcraft.translators.plan import (
    PlanContext,
    PlannedCommand,
    planning_error,
)
from cbpf.backend.solidcraft.translators.revolve import translate_revolve
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.scalar import ScalarIR, add_scalar
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyMoveIR,
    BodyPatternIR,
    BodyRenameIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    HoleIR,
    JointCutIR,
    PlasticIR,
    Reference,
    ScalarXYZ,
    ShapeIR,
    ShellIR,
)
from cbpf.ir.sheet_metal import is_direct_sheet_cut, valid_sheet_history
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Axis, Direction, Plane


def plan_boolean(
    shape: ShapeIR,
    geometry: BooleanIR,
    position: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
    *,
    moved_cylinder: tuple[ShapeIR, ...] | None = None,
    pattern_tool_chain: tuple[ShapeIR, ...] | None = None,
) -> int:
    """Preserve direct applied features and exact composite tool dependencies."""
    if moved_cylinder is not None:
        if (
            position != (0, 0, 0)
            or shape.feature_name is not None
            or any(context.is_copy_dependency(node) for node in moved_cylinder)
        ):
            raise planning_error(
                "Moved cylinder repeat requires an exclusive local join."
            )
        seed, center = _moved_cylinder_center(moved_cylinder, position)
        target = context.realize(geometry.left, position)
        return context.apply_primitive(seed, position, "join", target, center=center)
    right_geometry = geometry.right.geometry
    if (
        isinstance(right_geometry, BodyPatternIR)
        and not right_geometry.has_feature_source
    ):
        return _plan_pattern_tool(
            shape,
            geometry,
            right_geometry,
            position,
            context,
            translate,
            pattern_tool_chain,
        )
    if geometry.operation == "cut" and context.is_direct_pattern_source(shape):
        tool = geometry.right
        while isinstance(tool.geometry, BodyMoveIR):
            tool = tool.geometry.source
        if isinstance(tool.geometry, BooleanIR):
            leaves = _composed_cut_leaves(geometry.right, position, context)
            if leaves is None or len(leaves) < 2 or shape.feature_name is not None:
                raise planning_error(
                    "Patterned composite cuts require an unnamed union of "
                    "placed cylinder or cone tools."
                )
            target = context.realize(geometry.left, position)
            indices = []
            for leaf, center in leaves:
                target = context.apply_primitive(
                    leaf, position, "cut", target, center=center
                )
                indices.append(target)
            context.record_feature_indices(shape, tuple(indices))
            return target
    if isinstance(right_geometry, RevolveIR):
        if (
            geometry.operation not in {"join", "cut"}
            or position != (0, 0, 0)
            or geometry.right.position != (0, 0, 0)
            or geometry.right.name is not None
            or context.is_copy_dependency(geometry.right)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Direct revolve requires an unshifted unnamed join or cut tool.",
                "backend_translation",
            )
        left = context.realize(geometry.left, position)
        revolution = translate_revolve(right_geometry)
        revolve_command = replace(revolution.command, operation=geometry.operation)
        return context.emit(
            PlannedCommand(
                revolve_command,
                left,
                revolution=revolution,
                expected_name=shape.name,
            )
        )
    if isinstance(right_geometry, LoftIR):
        if (
            geometry.operation not in {"join", "cut"}
            or position != (0, 0, 0)
            or geometry.right.position != (0, 0, 0)
            or geometry.right.name is not None
            or context.is_copy_dependency(geometry.right)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Direct loft requires an unshifted unnamed join or cut tool.",
                "backend_translation",
            )
        left = context.realize(geometry.left, position)
        loft = translate_loft(right_geometry)
        loft_command = replace(loft.command, operation=geometry.operation)
        return context.emit(
            PlannedCommand(
                loft_command,
                left,
                loft=loft,
                expected_name=shape.name,
            )
        )
    if (
        isinstance(right_geometry, AttachmentIR)
        and right_geometry.requires_observed_support
    ):
        if (
            right_geometry.target.owner is not geometry.left
            or geometry.operation != "join"
            or position != (0, 0, 0)
        ):
            raise planning_error(
                "Composite attachment requires its exact join receiver."
            )
        left = context.realize(geometry.left, position)
        right = context.attach(geometry.right, left)
        return context.emit(PlannedCommand(CombineCommand("join"), left, right))
    if (
        isinstance(right_geometry, ExtrudeIR)
        and isinstance(right_geometry.source, SketchIR)
        and isinstance(right_geometry.source.plane, (Face, Reference))
        and (
            right_geometry.is_unbounded
            or isinstance(right_geometry.source.plane, Face)
            or right_geometry.source.plane.is_extrusion_datum
        )
    ):
        plane = right_geometry.source.plane
        historical_cap = (
            isinstance(plane, Reference)
            and plane.is_extrusion_datum
            and not right_geometry.is_unbounded
            and _has_material_owner(geometry.left, plane.owner)
        )
        if (
            (plane.owner is not geometry.left and not historical_cap)
            or geometry.operation not in {"join", "cut"}
            or position != (0, 0, 0)
            or geometry.right.position != (0, 0, 0)
            or geometry.right.name is not None
            or context.is_copy_dependency(geometry.right)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Face extrusion requires the exact unshifted Boolean source.",
                "backend_translation",
            )
        left = context.realize(geometry.left, position)
        return _emit_face_extrusion(
            right_geometry, geometry.operation, left, shape.name, context, translate
        )
    if (
        isinstance(right_geometry, ExtrudeIR)
        and right_geometry.has_reference_extent
        and not right_geometry.is_unbounded
        and isinstance(right_geometry.source, SketchIR)
        and isinstance(right_geometry.source.plane, (Plane, ConstructionPlaneIR))
        and geometry.operation in {"join", "cut"}
    ):
        if (
            position != (0, 0, 0)
            or geometry.right.position != (0, 0, 0)
            or geometry.right.name is not None
            or geometry.right.feature_name is not None
            or geometry.right.operation_name is not None
            or geometry.right.material is not None
            or geometry.right.appearance is not None
            or context.is_copy_dependency(geometry.right)
            or (right_geometry.to_next and geometry.operation != "cut")
        ):
            raise planning_error(
                "Reference extent requires an exact unshifted receiver."
            )
        left = context.realize(geometry.left, position)
        return _emit_face_extrusion(
            right_geometry, geometry.operation, left, shape.name, context, translate
        )
    if (
        geometry.operation == "cut"
        and isinstance(right_geometry, ExtrudeIR)
        and isinstance(right_geometry.source, SketchIR)
        and isinstance(right_geometry.source.plane, Plane)
        and (
            len(right_geometry.source.entities) > 1
            or (is_direct_sheet_cut(geometry) and valid_sheet_history(geometry.left))
        )
        and (
            not right_geometry.source.patterns
            or (is_direct_sheet_cut(geometry) and valid_sheet_history(geometry.left))
        )
        and not right_geometry.is_unbounded
        and position == (0, 0, 0)
        and geometry.right.position == (0, 0, 0)
        and geometry.right.name is None
        and geometry.right.feature_name is None
        and geometry.right.operation_name is None
        and geometry.right.material is None
        and geometry.right.appearance is None
        and not context.is_copy_dependency(geometry.right)
    ):
        # A detached multi-region tool need not create separate bodies.
        # Bind its native extrusion directly to the material receiver.
        left = context.realize(geometry.left, position)
        extrusion = translate(right_geometry)
        command = replace(extrusion.command, operation="cut")
        return context.emit(
            PlannedCommand(command, left, extrusion=extrusion, expected_name=shape.name)
        )
    # A union can use its completed right subtree as the native target.
    # This preserves the authored grouping without a temporary primitive body.
    if (
        geometry.operation == "join"
        and shape.name is None
        and not context.is_copy_dependency(geometry.left)
        and isinstance(
            geometry.left.geometry, (PrimitiveGeometryIR, AttachmentIR, AlignmentIR)
        )
        and isinstance(geometry.right.geometry, BooleanIR)
    ):
        right = context.realize(geometry.right, position)
        return _apply(geometry.left, position, "join", right, context)
    left = context.realize(geometry.left, position)
    return _apply(geometry.right, position, geometry.operation, left, context)


def plan_joint_cut(
    shape: ShapeIR,
    geometry: JointCutIR,
    parent: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
) -> int:
    """Lower the measured fixed-scalar finite-cut family without tool bodies."""
    tool = geometry.tool
    intent = tool.geometry
    if (
        parent != (0, 0, 0)
        or shape.position != (0, 0, 0)
        or shape.name is not None
        or shape.material is not None
        or shape.appearance is not None
        or tool.position != (0, 0, 0)
        or tool.name is not None
        or tool.feature_name is not None
        or tool.operation_name is not None
        or tool.material is not None
        or tool.appearance is not None
        or context.is_copy_dependency(tool)
        or not isinstance(intent, ExtrudeIR)
        or intent.through_all
        or intent.has_extended_extent
        or intent.direction not in (None, Direction.POSITIVE)
        or isinstance(intent.distance, tuple)
        or intent.bounds()[0] != 0
        or intent.taper_deg != 0
        or intent.profiles is not None
        or not isinstance(intent.source, SketchIR)
        or intent.source.plane is not Plane.XY
        or intent.source.origin is not None
        or intent.source.rotation is not None
        or intent.source.offset != 0
        or intent.source.patterns
        or intent.source.projections
        or intent.source.dimensions is not None
        or not all(
            isinstance(entity, (Rectangle2DIR, Circle2DIR))
            for entity in intent.source.entities
        )
        or not all(_stable_joint_target(target) for target in geometry.targets)
    ):
        raise planning_error(
            "Joint cut requires stable independent Box or axial Cylinder results and a finite XY sketch."
        )
    targets = tuple(context.realize(target, parent) for target in geometry.targets)
    extrusion = translate(intent)
    command = replace(extrusion.command, operation="cut")
    return context.emit(
        PlannedCommand(command, extrusion=extrusion, fixed_targets=targets)
    )


def _stable_joint_target(node: ShapeIR) -> bool:
    """Recognize only the measured stable scalar source history."""
    if (
        node.material is not None
        or node.appearance is not None
        or node.feature_name is not None
        or node.operation_name is not None
    ):
        return False
    if isinstance(node.geometry, BodyMoveIR):
        return _stable_joint_target(node.geometry.source)
    return isinstance(node.geometry, BoxIR) or (
        isinstance(node.geometry, CylinderIR) and node.geometry.axis is Axis.Z
    )


def _plan_pattern_tool(
    shape: ShapeIR,
    boolean: BooleanIR,
    pattern: BodyPatternIR,
    position: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
    chain: tuple[ShapeIR, ...] | None,
) -> int:
    """Apply one eligible ordinary seed and repeat its observed material feature."""
    seed = pattern.source
    attached = isinstance(seed.geometry, ExtrudeIR) and _attached_pattern_seed(
        boolean, pattern, seed.geometry
    )
    if (
        boolean.operation not in {"join", "cut"}
        or position != (0, 0, 0)
        or boolean.right.position != (0, 0, 0)
        or shape.feature_name is not None
        or pattern.kind != "rectangular"
        or pattern.alignment != ("start", "start")
        or pattern.reversed != (False, False)
        or pattern.suppress
        or (
            not isinstance(seed.geometry, CylinderIR) and not attached and chain is None
        )
        or (
            chain is not None
            and (pattern.direction != (1, 0, 0) or pattern.direction2 != (0, 1, 0))
        )
        or any(
            node.name is not None
            or node.feature_name is not None
            or node.operation_name is not None
            or node.material is not None
            or node.appearance is not None
            or context.is_copy_dependency(node)
            for node in (boolean.right, *(chain or (seed,)))
        )
    ):
        raise planning_error(
            "Body pattern results are terminal outside the supported material tools."
        )
    target = context.realize(boolean.left, position)
    if isinstance(seed.geometry, ExtrudeIR):
        index = _emit_face_extrusion(
            seed.geometry,
            "join",
            target,
            shape.name,
            context,
            translate,
            pattern_source=True,
        )
    elif chain is not None:
        primitive, center = _moved_cylinder_center(chain, position)
        index = context.apply_primitive(
            primitive,
            position,
            boolean.operation,
            target,
            center=center,
            pattern_source=True,
        )
    else:
        index = context.apply_primitive(
            seed, position, boolean.operation, target, pattern_source=True
        )
    return emit_pattern(pattern, index, (index,), context)


def _moved_cylinder_center(
    chain: tuple[ShapeIR, ...], position: tuple[float, float, float]
) -> tuple[ShapeIR, ScalarXYZ]:
    """Compose relative offsets without evaluating the cylinder parameters."""
    offset: ScalarXYZ = position
    for node in chain[:-1]:
        move = node.geometry
        assert isinstance(move, BodyMoveIR)
        x, y, z = offset
        px, py, pz = node.position
        dx, dy, dz = move.offset
        offset = (
            add_scalar(add_scalar(x, px), dx),
            add_scalar(add_scalar(y, py), dy),
            add_scalar(add_scalar(z, pz), dz),
        )
    seed = chain[-1]
    x, y, z = offset
    cx, cy, cz = seed.primitive_center_coordinates()
    center = (add_scalar(x, cx), add_scalar(y, cy), add_scalar(z, cz))
    return seed, center


def _attached_pattern_seed(
    boolean: BooleanIR, pattern: BodyPatternIR, extrusion: ExtrudeIR
) -> bool:
    """Recognize the bounded exact face-attached rectangle or annulus."""
    sketch = extrusion.source
    if (
        boolean.operation != "join"
        or pattern.source.position != (0, 0, 0)
        or pattern.direction != (1, 0, 0)
        or pattern.direction2 != (0, 1, 0)
        or extrusion.through_all
        or extrusion.has_extended_extent
        or extrusion.distance is None
        or isinstance(extrusion.distance, tuple)
        or extrusion.direction not in (None, Direction.POSITIVE)
        or extrusion.bounds()[0] != 0
        or extrusion.taper_deg != 0
        or extrusion.profiles is not None
        or not isinstance(sketch, SketchIR)
        or not isinstance(sketch.plane, Face)
        or sketch.plane.owner is not boolean.left
        or sketch.patterns
        or sketch.projections
        or sketch.dimensions is not None
        or sketch.origin is not None
        or sketch.rotation is not None
        or sketch.offset != 0
    ):
        return False
    entities = sketch.entities
    if len(entities) == 1 and isinstance(entities[0], Rectangle2DIR):
        rectangle = entities[0]
        return not any(
            isinstance(value, ScalarIR)
            for value in (rectangle.length, rectangle.width, *rectangle.position)
        )
    if len(entities) == 2:
        first, second = entities
        if isinstance(first, Circle2DIR) and isinstance(second, Circle2DIR):
            return (
                not any(
                    isinstance(value, ScalarIR)
                    for value in (
                        first.diameter,
                        second.diameter,
                        *first.position,
                        *second.position,
                    )
                )
                and first.position == second.position
                and first.diameter != second.diameter
            )
    return False


def _emit_face_extrusion(
    intent: ExtrudeIR,
    operation: str,
    target: int,
    expected_name: str | None,
    context: PlanContext,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
    *,
    pattern_source: bool = False,
) -> int:
    """Emit the existing receiver-bound extrusion with its authored sketch."""
    extrusion = translate(intent)
    command = replace(extrusion.command, operation=operation)
    return context.emit(
        PlannedCommand(
            command,
            target,
            extrusion=extrusion,
            expected_name=expected_name,
            pattern_source=pattern_source,
        )
    )


def _apply(
    shape: ShapeIR,
    parent: tuple[float, float, float],
    operation: str,
    target: int,
    context: PlanContext,
) -> int:
    geometry = shape.geometry
    if isinstance(geometry, AttachmentIR) and geometry.requires_observed_support:
        raise planning_error("Composite attachment needs its exact live support.")
    if not context.is_copy_dependency(shape) and isinstance(
        geometry, (PrimitiveGeometryIR, AttachmentIR, AlignmentIR)
    ):
        return context.apply_primitive(shape, parent, operation, target)
    tool = context.realize(shape, parent)
    return context.emit(PlannedCommand(CombineCommand(operation), target, tool))


def _composed_cut_leaves(
    shape: ShapeIR, offset: ScalarXYZ, context: PlanContext
) -> list[tuple[ShapeIR, ScalarXYZ]] | None:
    """Distribute relative moves over an unnamed primitive union only."""
    if (
        context.is_copy_dependency(shape)
        or shape.name is not None
        or shape.feature_name is not None
        or shape.operation_name is not None
        or shape.material is not None
        or shape.appearance is not None
    ):
        return None
    geometry = shape.geometry
    x, y, z = offset
    if isinstance(geometry, (CylinderIR, ConeIR)):
        px, py, pz = shape.primitive_center_coordinates()
        return [(shape, (add_scalar(x, px), add_scalar(y, py), add_scalar(z, pz)))]
    px, py, pz = shape.position
    offset = (add_scalar(x, px), add_scalar(y, py), add_scalar(z, pz))
    if isinstance(geometry, BodyMoveIR):
        dx, dy, dz = geometry.offset
        x, y, z = offset
        return _composed_cut_leaves(
            geometry.source,
            (add_scalar(x, dx), add_scalar(y, dy), add_scalar(z, dz)),
            context,
        )
    if isinstance(geometry, BooleanIR) and geometry.operation == "join":
        left = _composed_cut_leaves(geometry.left, offset, context)
        right = _composed_cut_leaves(geometry.right, offset, context)
        if left is not None and right is not None:
            return left + right
    return None


def _has_material_owner(current: ShapeIR, owner: ShapeIR) -> bool:
    """Find an exact historical receiver before any later rigid transformation."""
    while current is not owner:
        if current.position != (0, 0, 0):
            return False
        geometry = current.geometry
        if isinstance(geometry, BooleanIR) and geometry.operation in {"join", "cut"}:
            current = geometry.left
        elif isinstance(
            geometry,
            (HoleIR, PlasticIR, ShellIR, EdgeModifierIR, BodyPatternIR, BodyRenameIR),
        ):
            current = geometry.source
        else:
            return False
    return True
