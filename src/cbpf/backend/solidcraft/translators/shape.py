"""Plan ordered solid Booleans and body moves without executing CAD."""

from dataclasses import dataclass, field, fields, is_dataclass, replace
from typing import Any

from cbpf.backend.core.execution import (
    ResultKey,
    ResultRef,
    result_keys_overlap,
    result_producer,
)
from cbpf.backend.core.references import local_owner_orientation
from cbpf.backend.solidcraft.commands import MoveCommand
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand
from cbpf.backend.solidcraft.commands.mirror import (
    FeatureMirrorCommand,
    RemoveCommand,
)
from cbpf.backend.solidcraft.commands.naming import CopyBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.rotate import RotateCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetFoldCommand,
    SheetHemCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
)
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.named_edges import NamedPick, plan_sheet_profile
from cbpf.backend.solidcraft.pattern_sources import (
    is_immediate_additive_pattern,
    moved_cylinder_chain,
    symbolic_cylinder_join_chain,
)
from cbpf.backend.solidcraft.presentation import (
    placement_presentation_sources,
    presentation_owners,
)
from cbpf.backend.solidcraft.translators.booleans import plan_boolean, plan_joint_cut
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.backend.solidcraft.translators.modifiers import plan_modifier
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.patterns import plan_pattern
from cbpf.backend.solidcraft.translators.plan import (
    AttachmentPlan as AttachmentPlan,
)
from cbpf.backend.solidcraft.translators.plan import JoinEdgePlan as JoinEdgePlan
from cbpf.backend.solidcraft.translators.plan import PlannedCommand as PlannedCommand
from cbpf.backend.solidcraft.translators.plan import authored_source_path
from cbpf.backend.solidcraft.translators.plan import planning_error as _copy_error
from cbpf.backend.solidcraft.translators.primitives3d.box import BoxTranslator
from cbpf.backend.solidcraft.translators.primitives3d.cone import ConeTranslator
from cbpf.backend.solidcraft.translators.primitives3d.cylinder import (
    CylinderTranslator,
)
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    PrimitiveTranslator,
)
from cbpf.backend.solidcraft.translators.primitives3d.sphere import SphereTranslator
from cbpf.backend.solidcraft.translators.primitives3d.torus import TorusTranslator
from cbpf.backend.solidcraft.translators.sheet_metal import (
    translate_sheet_continuation,
    translate_sheet_creation,
)
from cbpf.backend.solidcraft.translators.sketch_features import (
    SectionFeaturePlanner,
    plan_extrusion,
)
from cbpf.backend.solidcraft.translators.transforms import plan_transform
from cbpf.ir.component import ComponentIR, material_ownership
from cbpf.ir.configuration import SuppressionSwitchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.history import (
    RestrictedMaterial,
    Shape3DOperationIR,
    material_closure,
    material_dependencies,
    restricted_material,
)
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR, TorusIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR
from cbpf.ir.scalar import add_scalar, scalar_value
from cbpf.ir.shape import (
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyPatternIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    DraftIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    HoleIR,
    JointCutIR,
    PlasticIR,
    PrimitivePlacementIR,
    Reference,
    ScalarXYZ,
    ScaleIR,
    Shape3DIR,
    ShellIR,
    SplitIR,
    SplitSideIR,
    Translation3DIR,
)
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    is_optional_sheet_cut,
    valid_sheet_history,
)
from cbpf.ir.sketch import Circle2DIR, PathIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Edges, Faces, Keep, Plane
from cbpf.shared.geometry.frame import Frame
from cbpf.shared.geometry.scale_pivot import ScalePivot


class ShapeTranslator:
    """Preserve dependencies and local placements in a pure command plan."""

    def __init__(self) -> None:
        """Install supported primitive and section-feature translators."""
        translators: list[PrimitiveTranslator[Any]] = [
            BoxTranslator(),
            ConeTranslator(),
            CylinderTranslator(),
            SphereTranslator(),
            TorusTranslator(),
        ]
        self._extrude = ExtrudeTranslator()
        self._section_features = SectionFeaturePlanner()
        self._translators = {item.geometry_type: item for item in translators}

    def translate(self, model: ModelIR) -> list[PlannedCommand]:
        """Plan independent solid roots in declaration order."""
        return self.plan_model(model)[0]

    def validate_sheet_scope(
        self, model: ModelIR, *, owner: ComponentIR | None = None
    ) -> None:
        """Reject unqualified sheet compositions before native side effects."""
        if not any(_contains_sheet(obj, set()) for obj in model.objects):
            return
        if model.configuration is not None and not (
            model.configuration.switches
            and all(
                is_optional_sheet_cut(switch.feature)
                for switch in model.configuration.switches
            )
        ):
            raise _copy_error("Sheet configuration is not supported.")
        _validate_sheet_owner(model.objects, local=owner is not None)

    def plan_model(
        self,
        model: ModelIR,
        *,
        owner: ComponentIR | None = None,
        switches: tuple[SuppressionSwitchIR, ...] = (),
    ) -> tuple[list[PlannedCommand], tuple[ResultKey, ...]]:
        """Return ordered commands and the final result index of each root."""
        self.validate_sheet_scope(model, owner=owner)
        self.validate_pattern_tool_uses(model)
        commands: list[PlannedCommand] = []
        roots: list[ResultKey] = []
        if model.configuration is not None and model.configuration.switches:
            switches = model.configuration.switches
        copies = _CopyPlan(switches={id(switch.feature): switch for switch in switches})
        names = set()
        for obj in model.objects:
            if isinstance(obj, Shape3DIR):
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
            if not isinstance(obj, Shape3DIR):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Mixed or multiple planar roots are not supported.",
                    "backend_translation",
                )
            attached = self._native_root_attachment(
                obj, realized, root_ids, commands, copies
            )
            index = (
                self._realize_material(obj, (0, 0, 0), commands, copies)
                if attached is None
                else attached
            )
            if attached is not None:
                commands[attached] = _presentation(commands[attached], obj)
            roots.append(index)
            if isinstance(index, int):
                realized[id(obj)] = index
        for index in dict.fromkeys(copies.results.values()):
            if index not in roots and _available(index, commands):
                commands.append(PlannedCommand(RemoveCommand(), index))
        restricted_history: dict[ResultKey, RestrictedMaterial] = {}
        owner_restricted = (
            model.configuration is not None
            or bool(switches)
            or (
                owner is not None
                and (owner.material is not None or owner.appearance is not None)
            )
        )
        deferred_presentation: set[int] = set()
        copy_sources = {
            step.target_index
            for step in commands
            if isinstance(step.command, CopyBodyCommand)
        }
        for index, step in enumerate(commands):
            target_index = step.target_index
            if isinstance(step.tool, ResultRef) or any(
                isinstance(key, ResultRef) for key in step.fixed_targets
            ):
                raise _copy_error("Complete Split material results are terminal.")
            if (
                step.extrusion is not None
                and step.extrusion.independent_text
                and (
                    index not in roots
                    or step.material is not None
                    or step.appearance is not None
                )
            ):
                raise _copy_error(
                    "Independent lettering requires an unannotated terminal result."
                )
            if step.fixed_targets and (index not in roots or owner_restricted):
                raise _copy_error(
                    "Joint cut requires an unconfigured, unannotated root result."
                )
            stable_scalar_source = (
                isinstance(step.command, (ScaleCommand, SplitCommand))
                and target_index is not None
                and step.tool is None
                and commands[target_index].result_role == "single"
                and not owner_restricted
            )
            if isinstance(step.command, ScaleCommand) and (
                not stable_scalar_source
                or step.material is not None
                or step.appearance is not None
            ):
                raise _copy_error(
                    "Scale requires an unannotated transform chain and stable scalar source."
                )
            plain_continuation = not (
                step.tool is not None
                or step.fixed_targets
                or step.material is not None
                or step.appearance is not None
                or step.named_feature is not None
                or step.feature_target is not None
                or step.pattern_source
            )
            restriction = (
                restricted_history.get(step.target) if step.target is not None else None
            )
            if isinstance(step.target, ResultRef):
                producer = commands[step.target.producer].command
                if (
                    not isinstance(producer, SplitCommand)
                    or not producer.role_outputs
                    or step.target.role not in ("positive", "negative")
                ):
                    raise _copy_error("Expected an exact oriented Split producer.")
                restriction = RestrictedMaterial.RETAINED_SPLIT
            if restriction is None and isinstance(step.command, ScaleCommand):
                restriction = RestrictedMaterial.SCALED
            if restriction is not None:
                if (
                    not restriction.accepts(step.command.material_use)
                    or not plain_continuation
                ):
                    raise _copy_error(
                        "Scale history supports only ordered Scale, Move and Rotate."
                        if restriction is RestrictedMaterial.SCALED
                        else "Retained Split supports only relative Move."
                    )
                restricted_history[index] = restriction
                if restriction is RestrictedMaterial.RETAINED_SPLIT:
                    assert isinstance(step.command, MoveCommand)
                    commands[index] = replace(
                        step, command=replace(step.command, retained_split=True)
                    )
            if isinstance(step.command, SplitCommand) and (
                (
                    step.command.keep is Keep.BOTH
                    and not step.command.role_outputs
                    and index not in roots
                )
                or (step.command.role_outputs and step.command.keep is not Keep.BOTH)
                or not stable_scalar_source
            ):
                raise _copy_error(
                    "Split requires an unannotated result and stable scalar source."
                )
            if (
                isinstance(step.command, SplitCommand)
                and step.command.keep is not Keep.BOTH
            ):
                restricted_history[index] = RestrictedMaterial.RETAINED_SPLIT
            for dependency in (step.target, step.tool, *step.fixed_targets):
                if dependency is None:
                    continue
                source = commands[result_producer(dependency)]
                dependency_restriction = restricted_history.get(dependency)
                if dependency_restriction is not None and (
                    step.target != dependency
                    or restricted_history.get(index) is not dependency_restriction
                ):
                    raise _copy_error(
                        "Scale history cannot be used as an independent operand."
                        if dependency_restriction is RestrictedMaterial.SCALED
                        else "Retained Split cannot be an independent operand."
                    )
                if source.result_role == "terminal_joint":
                    raise _copy_error("Joint material results are terminal.")
                if (
                    source.result_role == "terminal_split"
                    and dependency_restriction is not RestrictedMaterial.RETAINED_SPLIT
                    and not (
                        dependency == step.target and isinstance(dependency, ResultRef)
                    )
                ):
                    raise _copy_error("Complete Split material results are terminal.")
                if dependency in step.fixed_targets and source.result_role != "single":
                    raise _copy_error(
                        "Fixed participants require stable scalar results."
                    )
                if source.result_role == "terminal_text":
                    raise _copy_error(
                        "Independent lettering is not a single-body operand."
                    )
                if source.presentation_sources and not isinstance(
                    step.command, (CopyBodyCommand, RemoveCommand)
                ):
                    if not (
                        dependency == step.target
                        and isinstance(step.command, MoveCommand)
                        and set(source.presentation_sources).issubset(
                            step.presentation_sources
                        )
                    ):
                        raise _copy_error(
                            "Apply material and appearance after geometry operations."
                        )
                    if result_producer(dependency) not in copy_sources:
                        deferred_presentation.add(result_producer(dependency))
                if source.result_role == "terminal_pattern" and not (
                    step.target == dependency
                    and step.tool is None
                    and step.target_demand == "complete_set"
                    and owner is None
                ):
                    raise _copy_error(
                        "Body pattern results are terminal; multi-body operations are deferred."
                    )
        for restriction, message in (
            (RestrictedMaterial.SCALED, "Scale history must end at one authored root."),
            (
                RestrictedMaterial.RETAINED_SPLIT,
                "Retained Split history must end at one authored root.",
            ),
        ):
            if any(
                kind is restriction and key not in roots and _available(key, commands)
                for key, kind in restricted_history.items()
            ):
                raise _copy_error(message)
        _bind_projection_sources(commands, roots, model.objects, owner)
        _validate_sheet_plan(commands, roots)
        for switch in switches:
            if id(switch.feature) not in copies.seen:
                continue
            matched = [
                (index, step)
                for index, step in enumerate(commands)
                if step.feature_target is switch.feature
            ]
            if len(matched) != 1:
                raise _copy_error("Optional cut needs one exact native operation.")
            index, step = matched[0]
            if (
                step.tool is not None
                or (
                    step.sheet_receiver
                    and not (
                        is_optional_sheet_cut(switch.feature)
                        and isinstance(step.command, ExtrudeCommand)
                        and step.command.operation == "cut"
                    )
                )
                or (not step.sheet_receiver and roots != [index])
            ):
                raise _copy_error(
                    "Optional suppression requires a direct cut without a tool body."
                )
        if any(not _available(index, commands) for index in roots):
            raise _copy_error("A final body was consumed by a later operation.")
        expected = {
            id(shape)
            for shape in presentation_owners(model)
            if isinstance(shape, Shape3DIR)
        }
        for index in deferred_presentation:
            commands[index] = replace(
                commands[index],
                material=None,
                appearance=None,
                presentation_sources=(),
            )
        assigned = {source for step in commands for source in step.presentation_sources}
        if assigned != expected:
            raise _copy_error(
                "Presentation must belong to an exact final body or copy source."
            )
        if owner is not None and (
            owner.material is not None or owner.appearance is not None
        ):
            _component_presentation(commands, roots, owner)
        return commands, tuple(roots)

    def validate_pattern_tool_uses(self, model: ModelIR) -> None:
        """Audit exclusive authored use of tools, complete sets and joint results."""
        paths, nodes, role_producers = material_ownership(model.objects)
        candidates: dict[int, tuple[Shape3DIR, ...]] = {}
        complete_sets: dict[int, tuple[Shape3DIR, ...]] = {}
        joint_results: dict[int, tuple[Shape3DIR, ...]] = {}
        split_results: dict[int, tuple[Shape3DIR, ...]] = {}
        scale_results: dict[int, tuple[Shape3DIR, ...]] = {}

        for key, node in nodes.items():
            geometry = node.geometry
            if isinstance(geometry, BooleanIR):
                pattern = geometry.right.geometry
                if (
                    isinstance(pattern, BodyPatternIR)
                    and not pattern.has_feature_source
                ):
                    chain = moved_cylinder_chain(pattern.source)
                    candidates[key] = (geometry.right, *(chain or (pattern.source,)))
            if isinstance(geometry, BodyPatternIR):
                chain = symbolic_cylinder_join_chain(geometry)
                if chain is not None:
                    candidates[id(geometry.source)] = chain
                prior = geometry.source.geometry
                if (
                    not geometry.has_feature_source
                    and isinstance(prior, BodyPatternIR)
                    and not prior.has_feature_source
                ):
                    complete_sets[key] = (geometry.source, prior.source)
            if isinstance(geometry, JointCutIR):
                joint_results[key] = material_closure(node)
            if isinstance(geometry, SplitIR):
                split_results[key] = material_closure(node)
            if isinstance(geometry, ScaleIR):
                scale_results[key] = material_closure(node)
        if (
            not candidates
            and not complete_sets
            and not joint_results
            and not split_results
            and not scale_results
        ):
            return
        incoming: dict[int, int] = {}
        seen: set[int] = set()

        def references(value: object) -> None:
            key = id(value)
            if isinstance(value, Shape3DIR):
                incoming[key] = incoming.get(key, 0) + 1
            if key in seen:
                return
            seen.add(key)
            if isinstance(value, tuple):
                for item in value:
                    references(item)
            elif is_dataclass(value) and not isinstance(value, type):
                for item in fields(value):
                    references(getattr(value, item.name))

        references(model)
        for key, operands in candidates.items():
            if paths[key] != 1 or any(
                paths.get(id(node)) != 1 or incoming.get(id(node)) != 1
                for node in operands
            ):
                raise _copy_error(
                    "A patterned Boolean tool and its seed require exclusive authored use."
                )

        for key, operands in complete_sets.items():
            if paths[key] != 1 or any(
                paths.get(id(node)) != 1 or incoming.get(id(node)) != 1
                for node in operands
            ):
                raise _copy_error(
                    "A complete-set producer and its seed require exclusive authored use."
                )

        for members in joint_results.values():
            if any(incoming.get(id(node)) != 1 for node in members):
                raise _copy_error(
                    "Joint cut dependencies require exclusive authored use."
                )
        for members in split_results.values():
            if any(
                incoming.get(id(node)) != (2 if id(node) in role_producers else 1)
                for node in members
            ):
                raise _copy_error("Split dependencies require exclusive authored use.")
        for members in scale_results.values():
            if any(incoming.get(id(node)) != 1 for node in members):
                raise _copy_error("Scale dependencies require exclusive authored use.")

    def validate_copy_groups(self, groups: list[ModelIR]) -> None:
        """Reject shared copy dependencies across separately executed groups."""
        seen: set[int] = set()
        tracked: set[int] = set()
        for group in groups:
            copies = _CopyPlan()
            for obj in group.objects:
                if isinstance(obj, Shape3DIR):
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

    def translate_shape(self, shape: Shape3DIR) -> list[PlannedCommand]:
        """Plan one root, including any source cleanup operations."""
        return self.translate(ModelIR((shape,)))

    def _native_root_attachment(
        self,
        shape: Shape3DIR,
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
            or not isinstance(support.literal_primitive_geometry(), BoxIR)
            or not isinstance(child.literal_primitive_geometry(), BoxIR)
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
        shape: Shape3DIR,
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
            not isinstance(child.literal_primitive_geometry(), (BoxIR, CylinderIR))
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
        shape: Shape3DIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> int:
        """Schedule native copies immediately after their exact source exists."""
        key = id(shape)
        geometry = shape.geometry
        if (
            isinstance(geometry, BooleanIR)
            and isinstance(geometry.right.geometry, BodyPatternIR)
            and not geometry.right.geometry.has_feature_source
            and (
                key in copies.pattern_sources
                or key in copies.switches
                or shape.feature_name is not None
            )
        ):
            raise _copy_error(
                "A patterned tool Boolean is not a single selectable feature."
            )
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
        commands[index] = replace(
            _presentation(commands[index], shape), authored_result=shape
        )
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
        switch = copies.switches.get(key)
        if switch is not None:
            commands[index] = replace(
                commands[index],
                feature_target=shape,
                initially_suppressed=(
                    is_optional_sheet_cut(shape) and switch.initially_suppressed
                ),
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
                        isinstance(geometry, EdgeModifierIR)
                        and isinstance(step.command, EdgeModifierCommand)
                    )
                    or (
                        isinstance(geometry, BooleanIR)
                        and getattr(step.command, "operation", None)
                        == geometry.operation
                    )
                    or (
                        isinstance(geometry, BodyPatternIR)
                        and geometry.has_feature_source
                        and isinstance(step.command, PatternCommand)
                        and bool(step.command.feature_sources)
                    )
                    or (
                        isinstance(geometry, FeatureMirrorIR)
                        and isinstance(step.command, FeatureMirrorCommand)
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

    def _realize_material(
        self,
        shape: Shape3DIR,
        parent: tuple[float, float, float],
        commands: list[PlannedCommand],
        copies: "_CopyPlan",
    ) -> ResultKey:
        """Resolve an exact output role or realize the ordinary material source."""
        geometry = shape.geometry
        if not isinstance(geometry, SplitSideIR):
            return self._realize(shape, parent, commands, copies)
        producer = geometry.producer
        partition = producer.geometry
        if (
            parent != (0, 0, 0)
            or not isinstance(partition, SplitIR)
            or not _box_split_source(partition.source)
        ):
            raise _copy_error("Independent Split sides require Box and relative Move.")
        key = id(producer)
        if key not in copies.role_producers:
            index = self._realize(producer, parent, commands, copies)
            step = commands[index]
            assert isinstance(step.command, SplitCommand)
            commands[index] = replace(
                step, command=replace(step.command, role_outputs=True)
            )
            copies.role_producers[key] = index
        return ResultRef(copies.role_producers[key], geometry.keep.value)

    def _emit_copies(
        self,
        source: Shape3DIR,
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
        shape: Shape3DIR,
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
        if copies.can_inline_translation(shape) or isinstance(
            geometry, (PrimitiveGeometryIR, PrimitivePlacementIR)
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
        if isinstance(geometry, JointCutIR):
            return plan_joint_cut(
                shape,
                geometry,
                parent,
                _PlanContext(self, commands, copies),
                self._extrude.translate,
            )
        if isinstance(geometry, ScaleIR):
            if parent != (0, 0, 0) or not _stable_scale_source(geometry.source):
                raise _copy_error(
                    "Scale requires a stable unannotated analytic primitive in its owner frame."
                )
            factors = (
                geometry.factor
                if isinstance(geometry.factor, tuple)
                else (geometry.factor,)
            )
            values = tuple(scalar_value(value) for value in factors)
            if not all(1e-9 < value < 1e6 for value in values):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "SolidCraft scale factors require 1e-9 < factor < 1e6.",
                    "backend_translation",
                )
            if isinstance(geometry.factor, tuple):
                x, y, z = geometry.factor
                wire: float | str | tuple[float | str, float | str, float | str] = (
                    native_scalar(x, ""),
                    native_scalar(y, ""),
                    native_scalar(z, ""),
                )
            else:
                wire = native_scalar(geometry.factor, "")
            origin = geometry.origin
            identity = all(value == 1 for value in values)
            if isinstance(origin, ScalePivot):
                if origin.kind == "center":
                    scale_command = ScaleCommand(wire, None, identity, about="centre")
                else:
                    px, py, pz = geometry.pivot_coordinates()
                    scale_command = ScaleCommand(
                        wire,
                        (scalar_value(px), scalar_value(py), scalar_value(pz)),
                        identity,
                        about="vertex",
                    )
            else:
                scale_command = ScaleCommand(wire, origin, identity)
            source = self._realize(geometry.source, parent, commands, copies)
            commands.append(PlannedCommand(scale_command, source))
            return len(commands) - 1
        if isinstance(geometry, SplitIR):
            if parent != (0, 0, 0) or not _stable_split_source(geometry.source):
                raise _copy_error(
                    "Split requires a stable unannotated source in its owner frame."
                )
            if geometry.keep is not Keep.BOTH and not _box_split_source(
                geometry.source
            ):
                raise _copy_error("Split retention requires Box and relative Move.")
            source = self._realize(geometry.source, parent, commands, copies)
            commands.append(
                PlannedCommand(SplitCommand(geometry.plane, keep=geometry.keep), source)
            )
            return len(commands) - 1
        if (
            isinstance(geometry, Translation3DIR)
            and restricted_material(shape) is RestrictedMaterial.RETAINED_SPLIT
        ):
            if parent != (0, 0, 0):
                raise _copy_error("Retained Split requires an owner-local Move.")
            position = parent
        else:
            position = _position(shape, parent)
        if isinstance(geometry, BodyPatternIR):
            return plan_pattern(
                shape, geometry, parent, _PlanContext(self, commands, copies)
            )
        if isinstance(
            geometry,
            (
                BodyMirrorIR,
                Translation3DIR,
                BodyRenameIR,
                BodyRotateIR,
                FeatureMirrorIR,
            ),
        ):
            return plan_transform(
                shape, geometry, position, _PlanContext(self, commands, copies)
            )
        if isinstance(geometry, (PlasticIR, HoleIR, ShellIR, DraftIR, EdgeModifierIR)):
            return plan_modifier(
                shape,
                geometry,
                position,
                _PlanContext(self, commands, copies),
                self._extrude.translate,
            )
        if isinstance(
            geometry,
            (
                SheetFoldIR,
                SheetEdgeFlangeIR,
                SheetHemIR,
                SheetPathFlangeIR,
                SheetPerforateIR,
            ),
        ):
            if position != (0, 0, 0):
                raise _copy_error("Sheet continuation requires unshifted geometry.")
            command, sheet_continuation_sketch = translate_sheet_continuation(geometry)
            source = self._realize(geometry.source, position, commands, copies)
            named_source = None
            groups: tuple[tuple[NamedPick, ...], ...] = ()
            if isinstance(command, (SheetEdgeFlangeCommand, SheetHemCommand)):
                if isinstance(command.edges, Edges):
                    members = command.edges.constituents()
                    if any(member.kind == "profile" for member in members):
                        path = geometry.source.operations.source_path("profile")
                        if not path or not isinstance(path[-1].producer, SheetBaseIR):
                            raise _copy_error("Missing named sheet base.")
                        named_source = authored_source_path(
                            _PlanContext(self, commands, copies), source, path[-1]
                        )[-1]
                        base = commands[named_source].sheet
                        if base is None:
                            raise _copy_error("Missing planned sheet base.")
                        groups = tuple(
                            plan_sheet_profile(
                                base.sketch, base.rule.expected[0], member
                            )
                            for member in members
                        )
            commands.append(
                PlannedCommand(
                    command,
                    source,
                    expected_name=shape.name,
                    sheet_continuation_sketch=sheet_continuation_sketch,
                    named_source=named_source,
                    named_groups=groups,
                    named_picks=tuple(
                        dict.fromkeys(pick for group in groups for pick in group)
                    ),
                )
            )
            return len(commands) - 1
        if isinstance(geometry, (SheetBaseIR, SheetContourFlangeIR)):
            if position != (0, 0, 0):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Sheet creation currently requires unshifted geometry.",
                    "backend_translation",
                )
            sheet = translate_sheet_creation(geometry, shape.name)
            commands.append(
                PlannedCommand(sheet.command, expected_name=shape.name, sheet=sheet)
            )
            return len(commands) - 1
        if self._section_features.supports(geometry):
            return self._section_features.standalone(
                shape, position, _PlanContext(self, commands, copies)
            )
        if isinstance(geometry, ExtrudeIR):
            return plan_extrusion(
                shape,
                geometry,
                position,
                _PlanContext(self, commands, copies),
                self._extrude.translate,
            )
        if not isinstance(geometry, BooleanIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"No solid translator for {type(geometry).__name__}.",
                "backend_translation",
            )
        return plan_boolean(
            shape,
            geometry,
            position,
            _PlanContext(self, commands, copies),
            self._extrude.translate,
            sections=self._section_features,
            moved_cylinder=copies.symbolic_cylinder_joins.get(id(shape)),
            pattern_tool_chain=(
                moved_cylinder_chain(geometry.right.geometry.source)
                if isinstance(geometry.right.geometry, BodyPatternIR)
                and not geometry.right.geometry.has_feature_source
                else None
            ),
        )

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

    dependencies: dict[int, list[Shape3DIR]] = field(default_factory=dict)
    results: dict[int, int] = field(default_factory=dict)
    role_producers: dict[int, int] = field(default_factory=dict)
    seen: set[int] = field(default_factory=set)
    names: set[str] = field(default_factory=set)
    named_features: set[str] = field(default_factory=set)
    pattern_sources: set[int] = field(default_factory=set)
    additive_pattern_sources: set[int] = field(default_factory=set)
    symbolic_cylinder_joins: dict[int, tuple[Shape3DIR, ...]] = field(
        default_factory=dict
    )
    applied_results: dict[int, tuple[int, ...]] = field(default_factory=dict)
    switches: dict[int, SuppressionSwitchIR] = field(default_factory=dict)

    def collect(self, shape: Shape3DIR) -> None:
        if id(shape) in self.seen:
            return
        self.seen.add(id(shape))
        if shape.name is not None:
            self.names.add(shape.name)
        geometry = shape.geometry
        if isinstance(geometry, BodyPatternIR):
            if is_immediate_additive_pattern(geometry):
                self.additive_pattern_sources.add(id(geometry.source))
            chain = symbolic_cylinder_join_chain(geometry)
            if chain is not None:
                self.symbolic_cylinder_joins[id(geometry.source)] = chain
        if isinstance(geometry, FeatureMirrorIR) or (
            isinstance(geometry, BodyPatternIR) and geometry.has_feature_source
        ):
            for source in geometry.feature_sources():
                selected = id(source)
                self.pattern_sources.add(selected)
        if isinstance(geometry, BodyCopyIR):
            self.dependencies.setdefault(id(geometry.source), []).append(shape)
        # Relative placement has its own support scheduling; do not treat its
        # child/support pair as independent material roots of this copy plan.
        if not isinstance(geometry, PrimitivePlacementIR):
            for dependency in material_dependencies(shape):
                self.collect(dependency)

    def can_inline_translation(self, shape: Shape3DIR) -> bool:
        """Use initial primitive placement only when no earlier result is required."""
        placement = shape.literal_placement_source()
        relative = placement[0].geometry if placement is not None else None
        return (
            isinstance(shape.geometry, Translation3DIR)
            and placement is not None
            and not (
                isinstance(relative, AttachmentIR)
                and relative.requires_observed_support
            )
            and all(
                id(node) not in self.dependencies
                and id(node) not in self.pattern_sources
                and id(node) not in self.switches
                and node.feature_name is None
                and node.operation_name is None
                and node.name == shape.name
                for node in shape.operations.snapshots()
                if node is not shape
            )
        )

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

    def realize(self, shape: Shape3DIR, parent: tuple[float, float, float]) -> int:
        result = self.realize_material(shape, parent)
        if not isinstance(result, int):
            raise _copy_error("Operation requires a scalar command result.")
        return result

    def realize_material(
        self, shape: Shape3DIR, parent: tuple[float, float, float]
    ) -> ResultKey:
        return self.translator._realize_material(
            shape, parent, self.commands, self.copies
        )

    def next_index(self) -> int:
        return len(self.commands)

    def emit(self, step: PlannedCommand) -> int:
        self.commands.append(step)
        return len(self.commands) - 1

    def step(self, index: int) -> PlannedCommand:
        return self.commands[index]

    def feature_indices(self, node: Shape3DIR) -> tuple[int, ...]:
        return self.copies.applied_results.get(id(node), ())

    def mirror_source_name(self, name: str) -> str:
        return self.copies.mirror_source_name(name, len(self.commands))

    def is_copy_dependency(self, node: Shape3DIR) -> bool:
        return id(node) in self.copies.dependencies

    def is_pattern_source(self, node: Shape3DIR) -> bool:
        return id(node) in self.copies.pattern_sources

    def is_additive_pattern_source(self, node: Shape3DIR) -> bool:
        return id(node) in self.copies.additive_pattern_sources

    def can_apply_primitive(self, shape: Shape3DIR) -> bool:
        """Check the same initial placement rule for a direct primitive tool."""
        return (
            not self.is_copy_dependency(shape)
            and not placement_presentation_sources(shape)
            and (
                isinstance(shape.geometry, (PrimitiveGeometryIR, PrimitivePlacementIR))
                or self.copies.can_inline_translation(shape)
            )
        )

    def record_feature_indices(self, node: Shape3DIR, indices: tuple[int, ...]) -> None:
        self.copies.applied_results[id(node)] = indices

    def attach(self, shape: Shape3DIR, support: int) -> int:
        return self.translator._native_attachment(
            shape, support, self.commands, self.copies
        )

    def apply_primitive(
        self,
        shape: Shape3DIR,
        parent: tuple[float, float, float],
        operation: str,
        target: int,
        *,
        center: ScalarXYZ | None = None,
        pattern_source: bool = False,
    ) -> int:
        primitive = shape.primitive_geometry()
        translator = self.translator._primitive_translator(primitive)
        position = _primitive_position(shape, parent) if center is None else center
        return self.emit(
            PlannedCommand(
                translator.translate(primitive, position, operation, None),
                target,
                pattern_source=pattern_source,
            )
        )


def _component_presentation(
    commands: list[PlannedCommand], roots: list[ResultKey], owner: ComponentIR
) -> None:
    """Resolve explicit inherited annotations before applying owner defaults."""
    explicit: list[tuple[MaterialIR | None, str | None]] = []
    for index, step in enumerate(commands):
        target = step.target_index
        inherited = explicit[target] if target is not None else (None, None)
        material = step.material or inherited[0]
        appearance = step.appearance or inherited[1]
        explicit.append((material, appearance))
        if index not in roots:
            continue
        if (
            isinstance(step.command, PatternCommand)
            and not step.command.feature_sources
        ) or (step.extrusion is not None and step.extrusion.independent_text):
            raise _copy_error("Component presentation requires single-body roots.")
        commands[index] = replace(
            step,
            material=material or owner.material,
            appearance=appearance or owner.appearance,
        )


def _presentation(step: PlannedCommand, shape: Shape3DIR) -> PlannedCommand:
    sources = placement_presentation_sources(shape)
    if not sources:
        return step
    if isinstance(step.command, PatternCommand) and (
        step.command.complete_set or not step.command.feature_sources
    ):
        raise _copy_error("Presentation requires exactly one final body.")
    return replace(
        step,
        material=next(
            (node.material for node in sources if node.material is not None), None
        ),
        appearance=next(
            (node.appearance for node in sources if node.appearance is not None), None
        ),
        presentation_sources=tuple(id(node) for node in sources),
    )


def _validate_sheet_owner(objects: tuple[object, ...], *, local: bool = False) -> None:
    """Check independent final sheet roots, not all geometry in their owner."""
    sheets = tuple(
        obj
        for obj in objects
        if not isinstance(obj, ComponentIR) and _contains_sheet(obj, set())
    )
    if sheets and (
        (not local and len(objects) != 1)
        or not all(isinstance(obj, Shape3DIR) for obj in objects)
        or not all(
            isinstance(obj, Shape3DIR) and _valid_final_sheet_root(obj)
            for obj in sheets
        )
    ):
        raise _copy_error(
            "Sheet creation requires one standalone sheet root "
            "or one local sheet root per component with qualified independent history."
        )
    for obj in objects:
        if isinstance(obj, ComponentIR):
            _validate_sheet_owner(obj.objects, local=True)


def _valid_final_sheet_root(root: Shape3DIR) -> bool:
    """Allow rigid placement only after the completed native sheet history."""
    current = root
    while isinstance(current.geometry, (Translation3DIR, BodyRotateIR)):
        if current.position != (0, 0, 0):
            return False
        current = current.geometry.source
    return valid_sheet_history(current)


def _validate_sheet_plan(
    commands: list[PlannedCommand], roots: list[ResultKey]
) -> None:
    """Mark each exact sheet chain and retain its receiver after final placement."""
    live: set[int] = set()
    placed: set[int] = set()
    known: set[int] = set()
    for index, step in enumerate(commands):
        command = step.command
        target = step.target_index
        if step.sheet is not None:
            valid = target is None and step.tool is None
        elif target in known or step.tool_index in known:
            rigid = isinstance(command, (MoveCommand, RotateCommand))
            valid = (
                target in live
                and step.tool is None
                and (
                    rigid
                    or (
                        target not in placed
                        and (
                            isinstance(
                                command,
                                (
                                    SheetFoldCommand,
                                    SheetEdgeFlangeCommand,
                                    SheetHemCommand,
                                    SheetPathFlangeCommand,
                                    SheetPerforateCommand,
                                    HoleCommand,
                                ),
                            )
                            or (
                                isinstance(command, CylinderCommand)
                                and command.operation == "cut"
                            )
                            or (
                                isinstance(command, ExtrudeCommand)
                                and command.operation == "cut"
                                and step.extrusion is not None
                            )
                            or (
                                isinstance(command, PatternCommand)
                                and command.kind == "rectangular"
                                and command.feature_sources == (target,)
                            )
                        )
                    )
                )
            )
            if valid:
                assert target is not None
                live.remove(target)
                if rigid:
                    placed.add(index)
        else:
            continue
        if not valid:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Sheet history requires linear native continuation per receiver.",
                "backend_translation",
            )
        known.add(index)
        live.add(index)
        commands[index] = replace(step, sheet_receiver=True)
    if not live.issubset(roots):
        raise _copy_error("Each independent sheet must remain an exact final body.")


def _bind_projection_sources(
    commands: list[PlannedCommand],
    roots: list[ResultKey],
    objects: tuple[object, ...],
    owner: ComponentIR | None,
) -> None:
    """Resolve exact earlier direct roots without a consuming material dependency."""
    for index, step in enumerate(commands):
        unsupported = [
            step.sheet.sketch if step.sheet is not None else None,
            step.pattern_path,
            step.sheet_continuation_sketch,
            *(
                step.section_feature.sketch_dependencies()
                if step.section_feature is not None
                else ()
            ),
        ]
        if any(sketch is not None and sketch.projections for sketch in unsupported):
            raise _copy_error("Projection requires a direct receiving extrusion root.")
        if step.extrusion is None or not step.extrusion.sketch.projections:
            continue
        sketch = step.extrusion.sketch
        receiving = [
            obj
            for obj, root in zip(objects, roots, strict=True)
            if root == index
            and isinstance(obj, Shape3DIR)
            and isinstance(obj.geometry, ExtrudeIR)
            and obj.geometry.source is sketch
            and obj.position == (0, 0, 0)
            and obj.geometry.profiles is None
            and obj.geometry.taper_deg == 0
        ]
        if (
            owner is not None
            or len(receiving) != 1
            or step.target is not None
            or step.tool is not None
        ):
            raise _copy_error(
                "Projection requires an unshifted independent extrusion root."
            )
        sources = []
        for projection in sketch.projections:
            matches = [
                root
                for obj, root in zip(objects, roots, strict=True)
                if obj is projection.source
            ]
            source_index = matches[0] if len(matches) == 1 else None
            if not isinstance(source_index, int) or source_index >= index:
                raise _copy_error("Projection requires an exact earlier source root.")
            source = commands[source_index]
            if (
                source.extrusion is None
                or source.extrusion.sketch is not projection.sketch
                or source.target is not None
                or source.tool is not None
            ):
                raise _copy_error("Projection source is not an exact direct extrusion.")
            sources.append(source_index)
        commands[index] = replace(step, projection_sources=tuple(sources))


def _contains_sheet(value: object, seen: set[int]) -> bool:
    if id(value) in seen:
        return False
    seen.add(id(value))
    if isinstance(value, Shape3DIR):
        if isinstance(
            value.geometry,
            (
                SheetBaseIR,
                SheetContourFlangeIR,
                SheetFoldIR,
                SheetEdgeFlangeIR,
                SheetHemIR,
                SheetPathFlangeIR,
                SheetPerforateIR,
            ),
        ):
            return True
        return any(_contains_sheet(node, seen) for node in material_dependencies(value))
    if isinstance(value, ComponentIR):
        return any(_contains_sheet(node, seen) for node in value.objects)
    if isinstance(value, SketchIR) and isinstance(value.plane, (Face, Reference)):
        return _contains_sheet(value.plane.owner, seen)
    return False


def _available(key: ResultKey, commands: list[PlannedCommand]) -> bool:
    index = result_producer(key)
    return not any(
        (step.tool is not None and result_keys_overlap(key, step.tool))
        or any(result_keys_overlap(key, target) for target in step.fixed_targets)
        or (
            step.target is not None
            and result_keys_overlap(key, step.target)
            and not step.command.preserves_target_result
        )
        for step in commands[index + 1 :]
    )


def _position(
    shape: Shape3DIR, parent: tuple[float, float, float]
) -> tuple[float, float, float]:
    if not isinstance(shape, Shape3DIR):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Expected a typed Shape3DIR.",
            "backend_translation",
        )
    x, y, z = parent
    try:
        px, py, pz = (
            shape.position
            if isinstance(shape.geometry, Translation3DIR)
            else shape.center_position()
        )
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
    shape: Shape3DIR, parent: tuple[float, float, float]
) -> ScalarXYZ:
    x, y, z = parent
    if isinstance(shape.geometry, PrimitivePlacementIR):
        return _position(shape, parent)
    px, py, pz = shape.primitive_center_coordinates()
    return (add_scalar(x, px), add_scalar(y, py), add_scalar(z, pz))


def _box_split_source(shape: Shape3DIR) -> bool:
    """Recognize the bounded convex family independently of initial result count."""
    for snapshot in shape.operations.snapshots():
        if not isinstance(snapshot.geometry, Translation3DIR):
            return isinstance(snapshot.geometry, BoxIR)
    return False


def _stable_split_source(shape: Shape3DIR) -> bool:
    """Bound initial material participation independently of observed body count."""
    source = _stable_source_root(shape, (Translation3DIR,))
    if source is None:
        return False
    geometry = source.geometry
    if isinstance(geometry, BoxIR):
        return True
    if not isinstance(geometry, ExtrudeIR):
        return False
    sketch = geometry.source
    return (
        isinstance(sketch, SketchIR)
        and sketch.plane is Plane.XY
        and len(sketch.entities) == 1
        and isinstance(sketch.entity_geometry(0), (Circle2DIR, PathIR, Rectangle2DIR))
        and not sketch.operations
        and not sketch.projections
        and sketch.dimensions is None
        and sketch.offset == 0
        and sketch.origin is None
        and sketch.rotation is None
        and geometry.profiles is None
        and not geometry.through_all
        and not geometry.has_extended_extent
        and geometry.distance is not None
        and not isinstance(geometry.distance, tuple)
        and geometry.direction in (None, Direction.POSITIVE)
        and geometry.taper_deg == 0
    )


def _stable_scale_source(shape: Shape3DIR) -> bool:
    """Require a stable analytic primitive history, not an observed singleton."""
    source = _stable_source_root(shape, (Translation3DIR, BodyRotateIR, ScaleIR))
    return source is not None and type(source.geometry) in (
        BoxIR,
        CylinderIR,
        SphereIR,
        ConeIR,
        TorusIR,
    )


def _stable_source_root(
    shape: Shape3DIR, transforms: tuple[type[Shape3DOperationIR], ...]
) -> Shape3DIR | None:
    """Resolve the first unannotated source outside the supported transforms."""
    for snapshot in shape.operations.snapshots():
        if (
            snapshot.material is not None
            or snapshot.appearance is not None
            or snapshot.feature_name is not None
            or snapshot.operation_name is not None
            or snapshot.feature_suppressed
        ):
            return None
        if not isinstance(snapshot.geometry, transforms):
            return snapshot
    return None
