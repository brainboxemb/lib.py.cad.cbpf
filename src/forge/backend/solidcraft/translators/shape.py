"""Plan ordered solid Booleans and body moves without executing CAD."""

from dataclasses import dataclass, field, replace
from typing import Any

from forge.backend.core.references import local_owner_orientation
from forge.backend.solidcraft.commands import (
    CombineCommand,
    MoveCommand,
)
from forge.backend.solidcraft.commands.align import AlignCommand
from forge.backend.solidcraft.commands.hole import HoleCommand
from forge.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from forge.backend.solidcraft.commands.naming import CopyBodyCommand, RenameBodyCommand
from forge.backend.solidcraft.commands.pattern import PatternCommand
from forge.backend.solidcraft.commands.rotate import RotateCommand
from forge.backend.solidcraft.presentation import presentation_owners
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.backend.solidcraft.translators.loft import translate_loft
from forge.backend.solidcraft.translators.modifiers import plan_modifier
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.patterns import plan_pattern
from forge.backend.solidcraft.translators.plan import (
    AttachmentPlan as AttachmentPlan,
)
from forge.backend.solidcraft.translators.plan import JoinEdgePlan as JoinEdgePlan
from forge.backend.solidcraft.translators.plan import PlannedCommand as PlannedCommand
from forge.backend.solidcraft.translators.plan import planning_error as _copy_error
from forge.backend.solidcraft.translators.primitives3d.box import BoxTranslator
from forge.backend.solidcraft.translators.primitives3d.cone import ConeTranslator
from forge.backend.solidcraft.translators.primitives3d.cylinder import (
    CylinderTranslator,
)
from forge.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from forge.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from forge.backend.solidcraft.translators.primitives3d.torus import TorusTranslator
from forge.backend.solidcraft.translators.revolve import translate_revolve
from forge.ir.component import ComponentIR
from forge.ir.dimensions import literal_dimension
from forge.ir.extrude import ExtrudeIR
from forge.ir.loft import LoftIR
from forge.ir.model import ModelIR
from forge.ir.operations.history import material_dependencies
from forge.ir.presentation import MaterialIR
from forge.ir.primitives3d import BoxIR, ConeIR, CylinderIR
from forge.ir.revolve import RevolveIR
from forge.ir.scalar import ScalarIR, add_scalar
from forge.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyMoveIR,
    BodyPatternIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    HoleIR,
    PlasticIR,
    Reference,
    ScalarXYZ,
    ShapeIR,
    ShellIR,
)
from forge.ir.sketch import SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Faces, Plane
from forge.shared.geometry.frame import Frame
from forge.shared.geometry.rotation import about_point


class ShapeTranslator:
    """Preserve dependencies and local placements in a pure command plan."""

    def __init__(self) -> None:
        """Install supported 3D primitive translators for this instance."""
        translators: list[PrimitiveTranslator[Any]] = [
            BoxTranslator(),
            ConeTranslator(),
            CylinderTranslator(),
            SphereTranslator(),
            TorusTranslator(),
        ]
        self._extrude = ExtrudeTranslator()
        self._translators = {item.geometry_type: item for item in translators}

    def translate(self, model: ModelIR) -> list[PlannedCommand]:
        """Plan independent solid roots in declaration order."""
        return self.plan_model(model)[0]

    def plan_model(
        self, model: ModelIR, *, owner: ComponentIR | None = None
    ) -> tuple[list[PlannedCommand], tuple[int, ...]]:
        """Return ordered commands and the final result index of each root."""
        commands: list[PlannedCommand] = []
        roots: list[int] = []
        copies = _CopyPlan()
        names = set()
        for obj in model.objects:
            if isinstance(obj, ShapeIR):
                if obj.name is not None:
                    if obj.name in names:
                        raise ForgeError(
                            "DUPLICATE_BODY_NAME",
                            f"Duplicate final body name: {obj.name}.",
                            "model_definition",
                        )
                    names.add(obj.name)
                copies.collect(obj)
        if not model.objects:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Expected at least one solid root.",
                "backend_translation",
            )
        realized: dict[int, int] = {}
        root_ids = {id(obj) for obj in model.objects}
        for obj in model.objects:
            if not isinstance(obj, ShapeIR):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Mixed or multiple planar roots are not supported.",
                    "backend_translation",
                )
            attached = self._native_root_attachment(
                obj, realized, root_ids, commands, copies
            )
            index = (
                self._realize(obj, (0, 0, 0), commands, copies)
                if attached is None
                else attached
            )
            if attached is not None:
                commands[index] = _presentation(commands[index], obj)
            roots.append(index)
            realized[id(obj)] = index
        for index in dict.fromkeys(copies.results.values()):
            if index not in roots and _available(index, commands):
                commands.append(PlannedCommand(RemoveCommand(), index))
        for step in commands:
            for dependency in (step.target, step.tool):
                if dependency is None:
                    continue
                source = commands[dependency]
                if source.presentation_owner is not None and not isinstance(
                    step.command, (CopyBodyCommand, RemoveCommand)
                ):
                    raise _copy_error(
                        "Apply material and appearance after geometry operations."
                    )
                command = source.command
                if isinstance(command, PatternCommand) and not command.feature_sources:
                    raise _copy_error(
                        "Body pattern results are terminal; multi-body operations are deferred."
                    )
        if any(not _available(index, commands) for index in roots):
            raise _copy_error("A final body was consumed by a later operation.")
        expected = {
            id(shape)
            for shape in presentation_owners(model)
            if isinstance(shape, ShapeIR)
        }
        assigned = {
            step.presentation_owner
            for step in commands
            if step.presentation_owner is not None
        }
        if assigned != expected:
            raise _copy_error(
                "Presentation must belong to an exact final body or copy source."
            )
        if owner is not None and (
            owner.material is not None or owner.appearance is not None
        ):
            _component_presentation(commands, roots, owner)
        return commands, tuple(roots)

    def validate_copy_groups(self, groups: list[ModelIR]) -> None:
        """Reject shared copy dependencies across separately executed groups."""
        seen: set[int] = set()
        tracked: set[int] = set()
        for group in groups:
            copies = _CopyPlan()
            for obj in group.objects:
                if isinstance(obj, ShapeIR):
                    copies.collect(obj)
            current = set(copies.dependencies)
            current.update(
                id(copy)
                for dependents in copies.dependencies.values()
                for copy in dependents
            )
            if current.intersection(seen) or tracked.intersection(copies.seen):
                raise _copy_error(
                    "Copy dependencies across component or placement boundaries "
                    "are not supported."
                )
            seen.update(copies.seen)
            tracked.update(current)

    def translate_shape(self, shape: ShapeIR) -> list[PlannedCommand]:
        """Plan one root, including any source cleanup operations."""
        return self.translate(ModelIR((shape,)))

    def _native_root_attachment(
        self,
        shape: ShapeIR,
        realized: dict[int, int],
        root_ids: set[int],
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int | None:
        """Use native history for the qualified same-owner cardinal Box case."""
        geometry = shape.geometry
        if not isinstance(geometry, AttachmentIR):
            return None
        support, child = geometry.target.owner, geometry.child.owner
        support_index = realized.get(id(support))
        if geometry.requires_observed_support:
            if support_index is None or id(child) in root_ids:
                raise _copy_error("Composite attachment needs its exact live support.")
            return self._native_attachment(shape, support_index, commands, copies)
        if (
            support_index is None
            or not isinstance(support.geometry, BoxIR)
            or not isinstance(child.geometry, BoxIR)
            or geometry.target.name != "top"
            or geometry.child.name != "bottom"
            or shape.position != (0, 0, 0)
            or shape.name != child.name
            or id(child) in root_ids
            or id(child) in copies.dependencies
            or id(shape) in copies.dependencies
        ):
            return None
        return self._native_attachment(shape, support_index, commands, copies)

    def _native_attachment(
        self,
        shape: ShapeIR,
        support_index: int,
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int:
        """Schedule one child against the already realized support identity."""
        geometry = shape.geometry
        assert isinstance(geometry, AttachmentIR)
        support, child = geometry.target.owner, geometry.child.owner
        child_face = Face(child, Faces.BOTTOM, local=geometry.requires_observed_support)
        support_face = Face(
            support, Faces.TOP, local=geometry.requires_observed_support
        )
        if geometry.requires_observed_support and (
            not isinstance(child.geometry, (BoxIR, CylinderIR))
            or shape.position != (0, 0, 0)
            or shape.name != child.name
            or id(child) in copies.dependencies
            or id(shape) in copies.dependencies
            or not _available(support_index, commands)
            or local_owner_orientation(support_face) != Frame()
            or child.orientation_frame() != Frame()
        ):
            raise _copy_error(
                "Composite TOP placement requires an unshifted Cartesian "
                "Box or Cylinder child and exact live support."
            )
        source = self._realize(child, (0, 0, 0), commands, copies)
        commands.append(
            PlannedCommand(
                AlignCommand(),
                source,
                attachment=AttachmentPlan(support_index, child_face, support_face),
            )
        )
        offset = geometry.surface_offset
        if offset is not None and offset != (0, 0):
            x, y = offset
            commands.append(
                PlannedCommand(
                    MoveCommand((native_scalar(x), native_scalar(y), 0), None),
                    len(commands) - 1,
                )
            )
        return len(commands) - 1

    def _realize(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int:
        """Schedule native copies immediately after their exact source exists."""
        key = id(shape)
        tracked = key in copies.dependencies or isinstance(shape.geometry, BodyCopyIR)
        if tracked and parent != (0, 0, 0):
            raise _copy_error(
                "Copy dependencies require unshifted owner-local sources."
            )
        if key in copies.results:
            index = copies.results[key]
            if not _available(index, commands):
                raise _copy_error("A copied source handle has already been consumed.")
            return index
        if isinstance(shape.geometry, BodyCopyIR):
            self._realize(shape.geometry.source, (0, 0, 0), commands, copies)
            return copies.results[key]
        try:
            index = self._realize_geometry(shape, parent, commands, copies)
        except ForgeError as error:
            if error.code != "SYMBOLIC_GEOMETRY_UNSUPPORTED":
                raise
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"Numeric-only native lowering for {type(shape.geometry).__name__}.",
                "backend_translation",
                details={
                    "cause": error.code,
                    "operation": type(shape.geometry).__name__,
                },
            ) from error
        commands[index] = _presentation(commands[index], shape)
        if shape.feature_name is not None:
            if shape.feature_name in copies.named_features:
                raise _copy_error("Duplicate named feature in owner.")
            copies.named_features.add(shape.feature_name)
            commands[index] = replace(
                commands[index],
                named_feature=shape.feature_name,
                feature_suppressed=shape.feature_suppressed,
                feature_target=shape,
            )
        if key in copies.pattern_sources:
            indices = copies.applied_results.get(key, (index,))
            geometry = shape.geometry
            for feature_index in indices:
                step = commands[feature_index]
                if step.target is None or not (
                    (
                        isinstance(geometry, HoleIR)
                        and isinstance(step.command, HoleCommand)
                    )
                    or (
                        isinstance(geometry, BooleanIR)
                        and getattr(step.command, "operation", None)
                        == geometry.operation
                    )
                ):
                    raise ForgeError(
                        "BACKEND_UNSUPPORTED_OPERATION",
                        "Selected operation has no exact native feature realization.",
                        "backend_translation",
                    )
                commands[feature_index] = replace(step, pattern_source=True)
            copies.applied_results[key] = indices
        if tracked:
            copies.results[key] = index
            self._emit_copies(shape, index, commands, copies)
        return index

    def _emit_copies(
        self,
        source: ShapeIR,
        index: int,
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> None:
        for copy in copies.dependencies.get(id(source), []):
            if copy.position != (0, 0, 0):
                raise _copy_error(
                    "Move a copied body using an explicit move operation."
                )
            commands.append(
                _presentation(PlannedCommand(CopyBodyCommand(copy.name), index), copy)
            )
            result = len(commands) - 1
            copies.results[id(copy)] = result
            self._emit_copies(copy, result, commands, copies)

    def _realize_geometry(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int:
        """Append a subtree's commands and return its final result index.

        The parent offset is accumulated once. Composite moves are native
        operations on an already realized body, not flattened transforms.
        """
        geometry = shape.geometry
        if isinstance(geometry, AttachmentIR) and geometry.requires_observed_support:
            raise _copy_error("Composite attachment needs its exact live support.")
        if type(geometry) in self._translators or isinstance(
            geometry, (AttachmentIR, AlignmentIR)
        ):
            primitive = shape.primitive_geometry()
            translator = self._primitive_translator(primitive)
            name = shape.name
            if name is None:
                name = translator.name
                if commands:
                    name += str(len(commands) + 1)
            commands.append(
                PlannedCommand(
                    translator.translate(
                        primitive, _primitive_position(shape, parent), "new", name
                    ),
                    expected_name=shape.name,
                )
            )
            return len(commands) - 1
        position = _position(shape, parent)
        if isinstance(geometry, BodyPatternIR):
            return plan_pattern(
                shape, geometry, parent, _PlanContext(self, commands, copies)
            )
        if isinstance(geometry, BodyRotateIR):
            source = self._realize(geometry.source, (0, 0, 0), commands, copies)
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
                        commands.append(PlannedCommand(rotation, result))
                        result = len(commands) - 1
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
                commands.append(PlannedCommand(RotateCommand(matrix), source))
                result = len(commands) - 1
            if position != (0, 0, 0):
                commands.append(PlannedCommand(MoveCommand(position, None), result))
                result = len(commands) - 1
            return result
        if isinstance(geometry, BodyRenameIR):
            source = self._realize(geometry.source, position, commands, copies)
            if geometry.source.name == geometry.name:
                return source
            commands.append(PlannedCommand(RenameBodyCommand(geometry.name), source))
            return len(commands) - 1
        if isinstance(geometry, BodyMirrorIR):
            source = self._realize(geometry.source, (0, 0, 0), commands, copies)
            if shape.name is not None:
                # A removed body's name remains reserved by its history.
                # Rename the source before reflecting it, then create the
                # native mirror directly under the released authored name.
                temporary = copies.mirror_source_name(shape.name, len(commands))
                commands.append(PlannedCommand(RenameBodyCommand(temporary), source))
                source = len(commands) - 1
            commands.append(
                PlannedCommand(
                    MirrorCommand(geometry.plane, result_name=shape.name),
                    source,
                    expected_name=shape.name,
                )
            )
            mirrored = len(commands) - 1
            commands.append(PlannedCommand(RemoveCommand(), source))
            if position != (0, 0, 0):
                commands.append(PlannedCommand(MoveCommand(position, None), mirrored))
                return len(commands) - 1
            return mirrored
        if isinstance(geometry, (PlasticIR, HoleIR, ShellIR, EdgeModifierIR)):
            return plan_modifier(
                shape,
                geometry,
                position,
                _PlanContext(self, commands, copies),
                self._extrude.translate,
            )
        if isinstance(geometry, BodyMoveIR):
            source = self._realize(geometry.source, position, commands, copies)
            dx, dy, dz = geometry.offset
            move = MoveCommand(
                (native_scalar(dx), native_scalar(dy), native_scalar(dz)), None
            )
            commands.append(PlannedCommand(move, source))
            return len(commands) - 1
        if isinstance(geometry, RevolveIR):
            revolution = translate_revolve(geometry)
            revolve_command = replace(revolution.command, body_name=shape.name)
            commands.append(
                PlannedCommand(
                    revolve_command, revolution=revolution, expected_name=shape.name
                )
            )
            if position != (0, 0, 0):
                commands.append(
                    PlannedCommand(MoveCommand(position, None), len(commands) - 1)
                )
            return len(commands) - 1
        if isinstance(geometry, LoftIR):
            loft = translate_loft(geometry)
            loft_command = replace(loft.command, body_name=shape.name)
            commands.append(
                PlannedCommand(loft_command, loft=loft, expected_name=shape.name)
            )
            if position != (0, 0, 0):
                commands.append(
                    PlannedCommand(MoveCommand(position, None), len(commands) - 1)
                )
            return len(commands) - 1
        if isinstance(geometry, ExtrudeIR):
            if geometry.through_all or (
                isinstance(geometry.source, SketchIR)
                and isinstance(geometry.source.plane, Face)
            ):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Use a native face extrusion on its exact Boolean source.",
                    "backend_translation",
                )
            extrusion = self._extrude.translate(geometry, f"Profile{len(commands) + 1}")
            command = replace(extrusion.command, body_name=shape.name)
            commands.append(
                PlannedCommand(command, extrusion=extrusion, expected_name=shape.name)
            )
            if position != (0, 0, 0):
                commands.append(
                    PlannedCommand(MoveCommand(position, None), len(commands) - 1)
                )
            return len(commands) - 1
        if not isinstance(geometry, BooleanIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"No solid translator for {type(geometry).__name__}.",
                "backend_translation",
            )
        right_geometry = geometry.right.geometry
        if geometry.operation == "cut" and id(shape) in copies.direct_pattern_sources:
            tool = geometry.right
            while isinstance(tool.geometry, BodyMoveIR):
                tool = tool.geometry.source
            if isinstance(tool.geometry, BooleanIR):
                leaves = _composed_cut_leaves(geometry.right, position, copies)
                if leaves is None or len(leaves) < 2 or shape.feature_name is not None:
                    raise _copy_error(
                        "Patterned composite cuts require an unnamed union of "
                        "placed cylinder or cone tools."
                    )
                target = self._realize(geometry.left, position, commands, copies)
                indices = []
                for leaf, center in leaves:
                    primitive = leaf.primitive_geometry()
                    translator = self._primitive_translator(primitive)
                    commands.append(
                        PlannedCommand(
                            translator.translate(primitive, center, "cut", None),
                            target,
                        )
                    )
                    target = len(commands) - 1
                    indices.append(target)
                copies.applied_results[id(shape)] = tuple(indices)
                return target
        if isinstance(right_geometry, RevolveIR):
            if (
                geometry.operation not in {"join", "cut"}
                or position != (0, 0, 0)
                or geometry.right.position != (0, 0, 0)
                or geometry.right.name is not None
                or id(geometry.right) in copies.dependencies
            ):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Direct revolve requires an unshifted unnamed join or cut tool.",
                    "backend_translation",
                )
            left = self._realize(geometry.left, position, commands, copies)
            revolution = translate_revolve(right_geometry)
            revolve_command = replace(revolution.command, operation=geometry.operation)
            commands.append(
                PlannedCommand(
                    revolve_command,
                    left,
                    revolution=revolution,
                    expected_name=shape.name,
                )
            )
            return len(commands) - 1
        if isinstance(right_geometry, LoftIR):
            if (
                geometry.operation not in {"join", "cut"}
                or position != (0, 0, 0)
                or geometry.right.position != (0, 0, 0)
                or geometry.right.name is not None
                or id(geometry.right) in copies.dependencies
            ):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Direct loft requires an unshifted unnamed join or cut tool.",
                    "backend_translation",
                )
            left = self._realize(geometry.left, position, commands, copies)
            loft = translate_loft(right_geometry)
            loft_command = replace(loft.command, operation=geometry.operation)
            commands.append(
                PlannedCommand(
                    loft_command,
                    left,
                    loft=loft,
                    expected_name=shape.name,
                )
            )
            return len(commands) - 1
        if (
            isinstance(right_geometry, AttachmentIR)
            and right_geometry.requires_observed_support
        ):
            if (
                right_geometry.target.owner is not geometry.left
                or geometry.operation != "join"
                or position != (0, 0, 0)
            ):
                raise _copy_error(
                    "Composite attachment requires its exact join receiver."
                )
            left = self._realize(geometry.left, position, commands, copies)
            right = self._native_attachment(geometry.right, left, commands, copies)
            commands.append(PlannedCommand(CombineCommand("join"), left, right))
            return len(commands) - 1
        if (
            isinstance(right_geometry, ExtrudeIR)
            and isinstance(right_geometry.source, SketchIR)
            and isinstance(right_geometry.source.plane, (Face, Reference))
            and (
                right_geometry.through_all
                or isinstance(right_geometry.source.plane, Face)
                or right_geometry.source.plane.is_extrusion_datum
            )
        ):
            plane = right_geometry.source.plane
            historical_cap = (
                isinstance(plane, Reference)
                and plane.is_extrusion_datum
                and not right_geometry.through_all
                and _has_material_owner(geometry.left, plane.owner)
            )
            if (
                (plane.owner is not geometry.left and not historical_cap)
                or geometry.operation not in {"join", "cut"}
                or position != (0, 0, 0)
                or geometry.right.position != (0, 0, 0)
                or geometry.right.name is not None
                or id(geometry.right) in copies.dependencies
            ):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Face extrusion requires the exact unshifted Boolean source.",
                    "backend_translation",
                )
            left = self._realize(geometry.left, position, commands, copies)
            extrusion = self._extrude.translate(right_geometry)
            command = replace(extrusion.command, operation=geometry.operation)
            commands.append(
                PlannedCommand(
                    command, left, extrusion=extrusion, expected_name=shape.name
                )
            )
            return len(commands) - 1
        if (
            geometry.operation == "cut"
            and isinstance(right_geometry, ExtrudeIR)
            and isinstance(right_geometry.source, SketchIR)
            and isinstance(right_geometry.source.plane, Plane)
            and len(right_geometry.source.entities) > 1
            and not right_geometry.source.patterns
            and not right_geometry.through_all
            and position == (0, 0, 0)
            and geometry.right.position == (0, 0, 0)
            and geometry.right.name is None
            and geometry.right.feature_name is None
            and geometry.right.operation_name is None
            and geometry.right.material is None
            and geometry.right.appearance is None
            and id(geometry.right) not in copies.dependencies
        ):
            # A detached multi-region tool need not create separate bodies.
            # Bind its native extrusion directly to the material receiver.
            left = self._realize(geometry.left, position, commands, copies)
            extrusion = self._extrude.translate(right_geometry)
            command = replace(extrusion.command, operation="cut")
            commands.append(
                PlannedCommand(
                    command, left, extrusion=extrusion, expected_name=shape.name
                )
            )
            return len(commands) - 1
        # A union can use its completed right subtree as the native target.
        # This preserves the authored grouping without a temporary primitive body.
        if (
            geometry.operation == "join"
            and shape.name is None
            and id(geometry.left) not in copies.dependencies
            and not isinstance(
                geometry.left.geometry,
                (
                    BooleanIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    ShellIR,
                    HoleIR,
                    PlasticIR,
                    BodyRotateIR,
                    ExtrudeIR,
                    RevolveIR,
                    LoftIR,
                ),
            )
            and isinstance(geometry.right.geometry, BooleanIR)
        ):
            right = self._realize(geometry.right, position, commands, copies)
            return self._apply(geometry.left, position, "join", right, commands, copies)
        left = self._realize(geometry.left, position, commands, copies)
        return self._apply(
            geometry.right, position, geometry.operation, left, commands, copies
        )

    def _apply(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        operation: str,
        target: int,
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int:
        """Apply a primitive directly or realize a composite tool then combine.

        The returned index identifies the operation's observed result.
        """
        geometry = shape.geometry
        if isinstance(geometry, AttachmentIR) and geometry.requires_observed_support:
            raise _copy_error("Composite attachment needs its exact live support.")
        if id(shape) not in copies.dependencies and not isinstance(
            geometry,
            (
                BooleanIR,
                BodyMoveIR,
                BodyMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                ShellIR,
                HoleIR,
                PlasticIR,
                BodyRotateIR,
                ExtrudeIR,
                RevolveIR,
                LoftIR,
            ),
        ):
            primitive = shape.primitive_geometry()
            translator = self._primitive_translator(primitive)
            commands.append(
                PlannedCommand(
                    translator.translate(
                        primitive, _primitive_position(shape, parent), operation, None
                    ),
                    target,
                )
            )
        else:
            tool = self._realize(shape, parent, commands, copies)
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


@dataclass
class _CopyPlan:
    """Track only explicit copy dependencies by authored object identity."""

    dependencies: dict[int, list[ShapeIR]] = field(default_factory=dict)
    results: dict[int, int] = field(default_factory=dict)
    seen: set[int] = field(default_factory=set)
    names: set[str] = field(default_factory=set)
    named_features: set[str] = field(default_factory=set)
    pattern_sources: set[int] = field(default_factory=set)
    direct_pattern_sources: set[int] = field(default_factory=set)
    applied_results: dict[int, tuple[int, ...]] = field(default_factory=dict)

    def collect(self, shape: ShapeIR) -> None:
        if id(shape) in self.seen:
            return
        self.seen.add(id(shape))
        if shape.name is not None:
            self.names.add(shape.name)
        geometry = shape.geometry
        if isinstance(geometry, BodyPatternIR) and geometry.has_feature_source:
            selected = id(geometry.feature_source())
            self.pattern_sources.add(selected)
            if geometry.feature is None:
                self.direct_pattern_sources.add(selected)
        if isinstance(geometry, BodyCopyIR):
            self.dependencies.setdefault(id(geometry.source), []).append(shape)
        # Relative placement has its own support scheduling; do not treat its
        # child/support pair as independent material roots of this copy plan.
        if not isinstance(geometry, (AttachmentIR, AlignmentIR)):
            for dependency in material_dependencies(shape):
                self.collect(dependency)

    def mirror_source_name(self, name: str, index: int) -> str:
        """Reserve a deterministic temporary historical source label."""
        while True:
            candidate = f"__forge_mirror_{index}_{name[:80]}"
            if candidate not in self.names:
                self.names.add(candidate)
                return candidate
            index += 1


@dataclass
class _PlanContext:
    """Narrow operation-family access to the existing plan and copy state."""

    translator: ShapeTranslator
    commands: list[PlannedCommand]
    copies: _CopyPlan

    def realize(self, shape: ShapeIR, parent: tuple[float, float, float]) -> int:
        return self.translator._realize(shape, parent, self.commands, self.copies)

    def emit(self, step: PlannedCommand) -> int:
        self.commands.append(step)
        return len(self.commands) - 1

    def step(self, index: int) -> PlannedCommand:
        return self.commands[index]

    def feature_indices(self, node: ShapeIR) -> tuple[int, ...]:
        return self.copies.applied_results.get(id(node), ())


def _composed_cut_leaves(
    shape: ShapeIR, offset: ScalarXYZ, copies: _CopyPlan
) -> list[tuple[ShapeIR, ScalarXYZ]] | None:
    """Distribute relative moves over an unnamed primitive union only."""
    if (
        id(shape) in copies.dependencies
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
            copies,
        )
    if isinstance(geometry, BooleanIR) and geometry.operation == "join":
        left = _composed_cut_leaves(geometry.left, offset, copies)
        right = _composed_cut_leaves(geometry.right, offset, copies)
        if left is not None and right is not None:
            return left + right
    return None


def _component_presentation(
    commands: list[PlannedCommand], roots: list[int], owner: ComponentIR
) -> None:
    """Resolve explicit inherited annotations before applying owner defaults."""
    explicit: list[tuple[MaterialIR | None, str | None]] = []
    for index, step in enumerate(commands):
        inherited = explicit[step.target] if step.target is not None else (None, None)
        material = step.material or inherited[0]
        appearance = step.appearance or inherited[1]
        explicit.append((material, appearance))
        if index not in roots:
            continue
        if (
            isinstance(step.command, PatternCommand)
            and not step.command.feature_sources
        ):
            raise _copy_error("Component presentation requires single-body roots.")
        commands[index] = replace(
            step,
            material=material or owner.material,
            appearance=appearance or owner.appearance,
        )


def _presentation(step: PlannedCommand, shape: ShapeIR) -> PlannedCommand:
    if shape.material is None and shape.appearance is None:
        return step
    if isinstance(step.command, PatternCommand) and not step.command.feature_sources:
        raise _copy_error("Presentation requires exactly one final body.")
    return replace(
        step,
        material=shape.material,
        appearance=shape.appearance,
        presentation_owner=id(shape),
    )


def _available(index: int, commands: list[PlannedCommand]) -> bool:
    return not any(
        step.tool == index
        or (
            step.target == index
            and not isinstance(step.command, (CopyBodyCommand, MirrorCommand))
        )
        for step in commands[index + 1 :]
    )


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
    try:
        px, py, pz = shape.center_position()
    except ForgeError as error:
        if error.code != "SYMBOLIC_GEOMETRY_UNSUPPORTED":
            raise
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Native placement requires a numeric relative reference frame.",
            "backend_translation",
            details={"geometry": type(shape.geometry).__name__},
        ) from error
    return (x + px, y + py, z + pz)


def _primitive_position(
    shape: ShapeIR, parent: tuple[float, float, float]
) -> ScalarXYZ:
    x, y, z = parent
    if isinstance(shape.geometry, (AttachmentIR, AlignmentIR)):
        return _position(shape, parent)
    px, py, pz = shape.primitive_center_coordinates()
    return (add_scalar(x, px), add_scalar(y, py), add_scalar(z, pz))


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
