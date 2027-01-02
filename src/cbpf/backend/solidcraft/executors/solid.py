"""Execute owner-local solid plans."""

from __future__ import annotations

import math
from collections.abc import Set
from dataclasses import replace

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.box import BoxCommand
from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand
from cbpf.backend.solidcraft.commands.mirror import (
    FeatureMirrorCommand,
    MirrorCommand,
    RemoveCommand,
)
from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.plastic import PlasticCommand
from cbpf.backend.solidcraft.commands.profile_path import ProfilePathCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetFlangeCommand,
    SheetHemCommand,
    SheetPerforateCommand,
)
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.configuration import ConfigurationCommand
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.executors.sheet_metal import SheetMetalExecutor
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.executors.topology import TopologyExecutor
from cbpf.backend.solidcraft.faces import shell_descendants
from cbpf.backend.solidcraft.hole_entry import entry_rays, validate_entry
from cbpf.backend.solidcraft.presentation import apply_presentation
from cbpf.backend.solidcraft.results import (
    feature_identity,
    has_direct_pattern_feature_result,
    normalize_response,
    observe_fixed_owner,
    observe_split_roles,
    reconcile_feature_effects,
    requires_owner_observation,
    split_retention_members,
    split_role_members,
    validate_split_retention,
    validate_transition,
    verify_body_owner,
)
from cbpf.backend.solidcraft.shell_faces import shell_face_name
from cbpf.backend.solidcraft.sketch_projection import bind_projection
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir.component import ComponentIR
from cbpf.ir.configuration import SuppressionSwitchIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane
from cbpf.shared.geometry.plane import standard_frame


class SolidExecutor:
    """Execute one owner-local solid plan with exact observed identities."""

    def __init__(
        self,
        context: ExecutionContext,
        translator: ShapeTranslator,
        sketches: SketchExecutor,
    ) -> None:
        """Bind the native context, shape translator and sketch executor."""
        self._context = context
        self._shape_translator = translator
        self._sketches = sketches
        self._sheets = SheetMetalExecutor(context, sketches)
        self.topology = TopologyExecutor(context)

    def execute(
        self,
        model: ModelIR,
        *,
        configuration_names: dict[int, tuple[int, str]] | None = None,
        owner: ComponentIR | None = None,
        native_owner: int | None = None,
        switches: tuple[SuppressionSwitchIR, ...] = (),
    ) -> tuple[tuple[str, ...], tuple[int, ...], tuple[int, ...]]:
        """Execute one local solid plan using existing body identity binding."""
        session = self._context.session
        plan, roots = self._shape_translator.plan_model(
            model, owner=owner, switches=switches
        )
        if self._context.component_feature_names is not None:
            self._context.component_feature_names.clear()
        self._context.plane_owner = native_owner
        execution: BodyExecution[str, str] = BodyExecution()
        sketches: list[int] = []
        paths: dict[int, tuple[int, tuple[str, ...]]] = {}
        demanded = {source for step in plan for source in step.projection_sources}
        observed_sources: dict[int, tuple[int, tuple[tuple[str, ...], ...]]] = {}
        set_sources = {
            step.target for step in plan if step.target_demand == "complete_set"
        }
        features: list[int] = []
        suppressed_features: list[int] = []
        self.topology.begin(plan)
        for index, step in enumerate(plan):
            source_bindings: dict[str, str] = {}
            profile_bindings: dict[tuple[int, str], str] = {}
            profile_curves: tuple[tuple[str, ...], ...] = ()
            source_sketch: int | None = None
            expected_new_bodies = 1
            command, target, tool = step.bind_material(
                execution.operand, execution.operands, execution.fixed_operands
            )
            live = execution.live
            split_plane = command.plane if isinstance(command, SplitCommand) else None
            if isinstance(
                command, (MirrorCommand, FeatureMirrorCommand, SplitCommand)
            ) and isinstance(command.plane, ConstructionPlaneIR):
                command = replace(
                    command, plane=self._context.plane_reference(command.plane)
                )
            if isinstance(command, DraftCommand) and isinstance(
                command.neutral_plane, ConstructionPlaneIR
            ):
                command = replace(
                    command,
                    neutral_plane=self._context.plane_reference(command.neutral_plane),
                )
            if isinstance(command, RenameBodyCommand) and native_owner is not None:
                command = replace(
                    command,
                    name=self._available_body_name(command.name, target, live),
                )
            join_required = self.topology.prepare_join(index, command, target, tool)
            if step.attachment is not None:
                if not isinstance(command, AlignCommand) or target is None:
                    raise invalid_response("Expected one native attachment.")
                support = execution.operand(step.attachment.support)
                if support is None or support == target:
                    raise invalid_response(
                        "Expected a distinct live attachment support."
                    )
                child_face = self.topology.resolve_face(
                    step.attachment.child_face, target
                )
                support_face = self.topology.resolve_face(
                    step.attachment.target_face, support
                )
                if (
                    not child_face.exact
                    or not support_face.exact
                    or child_face.name is None
                    or support_face.name is None
                ):
                    raise ForgeError(
                        "BACKEND_UNSUPPORTED_OPERATION",
                        "Native attachment requires exact named faces.",
                        "backend_execution",
                    )
                command = command.bind_frames(
                    child_face.name, support, support_face.name
                )
            if step.plastic_face is not None:
                if not isinstance(command, PlasticCommand) or target is None:
                    raise invalid_response("Expected one attached native boss.")
                command = self._bind_plastic_floor(step.plastic_face, target, command)
            if step.hole_face is not None:
                if not isinstance(command, HoleCommand) or target is None:
                    raise invalid_response("Expected one attached native hole.")
                hole_support = self.topology.resolve_face(step.hole_face, target)
                sketch_id, point = self._sketches.create_hole_point(
                    hole_support, command, f"HolePoint{index + 1}"
                )
                sketches.append(sketch_id)
                command = command.bind_point(sketch_id, point)
            if step.sheet is not None:
                command, sketch_id = self._sheets.bind_base(
                    step.sheet,
                    command,
                    native_owner,
                    source_bindings
                    if self.topology.requires_named_source(index)
                    else None,
                )
                source_sketch = sketch_id
                sketches.append(sketch_id)
            if step.sheet_continuation_sketch is not None:
                command, sketch_id = self._sheets.bind_continuation(
                    step.sheet_continuation_sketch, command, target
                )
                sketches.append(sketch_id)
            if step.extrusion is not None:
                if not isinstance(command, ExtrudeCommand):
                    raise invalid_response("Expected an extrusion command.")
                sketch = step.extrusion.sketch
                face = None
                if isinstance(sketch.plane, Face):
                    if target is None:
                        raise invalid_response("Missing observed face support body.")
                    face = self.topology.resolve_face(sketch.plane, target)
                datum = step.extrusion.datum
                if datum is not None and datum.support is not None:
                    if target is None:
                        raise invalid_response("Missing observed datum support body.")
                    datum_face = self.topology.resolve_face(datum.support, target)
                    datum.validate_support(datum_face)
                    if datum.attach_face:
                        face = datum_face
                step.extrusion.validate_reference_planes(
                    face.normal if face is not None else None
                )
                sketch_id, curves, normal_sign, selected = self._sketches.create(
                    sketch,
                    face,
                    step.extrusion.pattern_selection,
                    source_bindings
                    if self.topology.requires_named_source(index)
                    else None,
                    profile_bindings=(
                        profile_bindings
                        if self.topology.requires_profile_source(index)
                        else None
                    ),
                    datum=datum,
                    allow_independent_text=step.extrusion.independent_text,
                    projected_sources=tuple(
                        bind_projection(projection, *observed_sources[source])
                        for projection, source in zip(
                            sketch.projections, step.projection_sources, strict=True
                        )
                    ),
                )
                profile_curves = curves
                if index in demanded:
                    observed_sources[index] = (sketch_id, curves)
                if step.extrusion.independent_text:
                    if not selected:
                        raise invalid_response("Missing text material regions.")
                    expected_new_bodies = len(selected)
                source_sketch = sketch_id
                if command.through_all and normal_sign < 0:
                    command = replace(
                        command,
                        direction=(
                            "positive"
                            if command.direction == "negative"
                            else "negative"
                        ),
                    )
                reference = step.extrusion
                command = replace(
                    command,
                    to_plane=self._extent_plane(reference.to_plane),
                    to_plane2=self._extent_plane(reference.to_plane2),
                    from_plane=self._extent_plane(reference.from_plane),
                )
                sketches.append(sketch_id)
                command = command.bind_sketch(
                    sketch_id,
                    selected or tuple(curves[i] for i in step.extrusion.selected),
                )
            if step.section_feature is not None:
                section_feature = step.section_feature
                section_feature.validate_command(command)
                dependencies = section_feature.sketch_dependencies()
                named_index = section_feature.named_source_index()
                if named_index is not None and not 0 <= named_index < len(dependencies):
                    raise invalid_response("Invalid section feature dependencies.")
                section_ids = []
                for section_index, section in enumerate(dependencies):
                    named = section_index == named_index
                    sketch_id, _, _, _ = self._sketches.create(
                        section,
                        named_bindings=(
                            source_bindings
                            if named and self.topology.requires_named_source(index)
                            else None
                        ),
                        require_single_profile=True,
                    )
                    section_ids.append(sketch_id)
                    sketches.append(sketch_id)
                    if named:
                        source_sketch = sketch_id
                command = section_feature.bind_sketches(command, tuple(section_ids))
            if (
                isinstance(command, (PatternCommand, FeatureMirrorCommand))
                and command.feature_sources
            ):
                command = command.bind_features(
                    tuple(execution.feature(index) for index in command.feature_sources)
                )
            guide = (
                step.pattern_path
                if step.section_feature is None
                else step.section_feature.guide()
            )
            if guide is not None:
                if not isinstance(command, (PatternCommand, ProfilePathCommand)):
                    raise invalid_response("Expected a command with a guide.")
                key = id(guide)
                if key not in paths:
                    path_id, boundaries, _, _ = self._sketches.create(guide)
                    if len(boundaries) != 1:
                        raise invalid_response("Expected one native path contour.")
                    paths[key] = (path_id, boundaries[0])
                    sketches.append(path_id)
                command = command.bind_path(*paths[key])
            if isinstance(command, ScaleCommand) and command.about == "vertex":
                command = self.topology.bind_scale_vertex(command, target)
            bound_faces = None
            if (
                isinstance(command, EdgeModifierCommand)
                and command.selection.kind != "points"
            ):
                command, bound_faces = self.topology.bind_edges(step, command, target)
            if isinstance(command, (SheetEdgeFlangeCommand, SheetHemCommand)):
                command = self.topology.bind_sheet_edges(command, target, step)
            shell_before = None
            if isinstance(command, ShellCommand):
                command, shell_before = self.topology.bind_shell(command, target)
            if isinstance(command, DraftCommand):
                command, bound_faces = self.topology.bind_draft(command, target, step)
            if isinstance(command, EdgeModifierCommand) and command.name is not None:
                command = replace(
                    command, name=self._context.physical_feature_name(command.name)
                )
            if (
                isinstance(command, BoxCommand)
                and command.operation == "new"
                and step.named_feature is not None
            ):
                command = replace(
                    command,
                    feature_name=self._context.physical_feature_name(
                        step.named_feature
                    ),
                )
            before_faces = self.topology.before_operation(index, target, bound_faces)
            perforation_before = None
            if isinstance(command, SheetPerforateCommand):
                perforation_before = self._sheets.observe_flat_pattern(target)
            fixed_owner_before = None
            fixed_owner_after = None
            retained_move = isinstance(command, MoveCommand) and command.retained_split
            if requires_owner_observation(command):
                fixed_owner_before = observe_fixed_owner(
                    native_payload(
                        session.call(
                            "execute", {"command": "component.list", "params": {}}
                        )
                    ),
                    0 if native_owner is None else native_owner,
                    live,
                    self._context.completed_body_names,
                )
            suppressed_transition = None
            if step.initially_suppressed:
                response, suppressed_transition = self._sheets.execute_suppressed(
                    command, step.sheet_receiver
                )
            else:
                response = self._context.execute(command)
                completed = self._context.completed_body_names
                if (
                    native_owner is not None
                    and completed
                    and (
                        (
                            isinstance(command, PatternCommand)
                            and command.kind == "rectangular"
                            and command.feature_sources
                            and not command.complete_set
                        )
                        or (
                            isinstance(command, SheetFlangeCommand)
                            and command.distance is None
                        )
                    )
                    and completed.intersection(normalize_response(response).changed)
                ):
                    identity = feature_identity(response, "Missing feature identity.")
                    detail = native_payload(
                        session.call(
                            "execute",
                            {
                                "command": "timeline.inspect",
                                "params": {"feature": identity},
                            },
                        )
                    )
                    response = reconcile_feature_effects(
                        response,
                        detail,
                        owner=native_owner,
                        live=live,
                        completed=completed,
                        target=target,
                    )
                    ownership = observe_fixed_owner(
                        native_payload(
                            session.call(
                                "execute", {"command": "component.list", "params": {}}
                            )
                        ),
                        native_owner,
                        live | set(normalize_response(response).created),
                        completed,
                    )
                    if ownership[native_owner] & completed:
                        raise invalid_response("Completed body in active component.")
            named_binding: tuple[int, str] | None = None
            configuration_key: int | None = None
            operation_features: list[int] = []
            topology_observation = self.topology.observe_transition(
                index, step, target, response, shell_before, before_faces
            )
            if (
                step.named_feature is not None
                or step.pattern_source
                or step.feature_target is not None
                or index in set_sources
            ):
                identity = feature_identity(
                    response, "Missing named native feature identity."
                )
                if (
                    has_direct_pattern_feature_result(command)
                    and step.pattern_source
                    and step.named_feature is None
                    and step.feature_target is None
                    and not step.feature_suppressed
                    and not step.initially_suppressed
                    and not step.sheet_receiver
                    and owner is None
                    and native_owner is None
                    and configuration_names is None
                ):
                    # Native FeatureResult already identifies the applied feature.
                    name = response.get("name")
                else:
                    observed = native_payload(
                        session.call(
                            "execute",
                            {
                                "command": "timeline.inspect",
                                "params": {"feature": identity},
                            },
                        )
                    )
                    name = observed.get("name")
                if not isinstance(name, str) or not name:
                    raise invalid_response("Missing observed feature name.")
                named_binding = (identity, name)
                if configuration_names is not None and step.feature_target is not None:
                    configuration_key = id(step.feature_target)
                    if configuration_key in configuration_names:
                        raise invalid_response("Repeated authored feature realization.")
                if step.extrusion is None and step.section_feature is None:
                    operation_features.append(identity)
            if step.extrusion is not None or step.section_feature is not None:
                operation_features.append(
                    feature_identity(response, "Invalid sketch-based feature identity.")
                )
            dependent = None
            if (
                isinstance(command, RemoveCommand)
                and index > 0
                and isinstance(plan[index - 1].command, MirrorCommand)
                and plan[index - 1].target == step.target
            ):
                # Removal may rebuild only the immediately preceding mirror.
                dependent = execution.operand(index - 1)
            if fixed_owner_before is not None:
                fixed_owner_after = native_payload(
                    session.call("execute", {"command": "component.list", "params": {}})
                )
            transition = suppressed_transition or validate_transition(
                command,
                response,
                target=target,
                tool=tool,
                live=live,
                completed=self._context.completed_body_names,
                expected_name=step.expected_name,
                native_owner=native_owner,
                dependent=dependent,
                named_feature=step.named_feature is not None,
                join_required=join_required,
                sheet_history=step.sheet_receiver,
                expected_new_bodies=expected_new_bodies,
                fixed_owner_before=fixed_owner_before,
                fixed_owner_after=fixed_owner_after,
            )
            if retained_move and transition.feature in features:
                raise invalid_response("Repeated retained Move feature identity.")
            role_members: tuple[str, str] | None = None
            oriented_members: tuple[str, str] | None = None
            if isinstance(command, SplitCommand) and (
                command.role_outputs or command.keep is not Keep.BOTH
            ):
                if transition.feature in features:
                    raise invalid_response("Repeated partition feature identity.")
                assert isinstance(split_plane, (Plane, ConstructionPlaneIR))
                if isinstance(split_plane, Plane):
                    origin = (0.0, 0.0, 0.0)
                    normal = standard_frame(split_plane).z
                else:
                    x, y, z = (scalar_value(value) for value in split_plane.origin)
                    origin = (x, y, z)
                    normal = split_plane.basis().z
                oriented_members = observe_split_roles(
                    command,
                    transition,
                    origin,
                    normal,
                    {
                        body: native_payload(
                            session.call(
                                "execute",
                                {"command": "model.faces", "params": {"body": body}},
                            )
                        )
                        for body in transition.identities
                    },
                )
                if command.role_outputs:
                    role_members = split_role_members(
                        command, transition, oriented_members
                    )
            retention_feature = None
            if isinstance(command, SplitCommand) and command.keep is not Keep.BOTH:
                assert fixed_owner_after is not None and oriented_members is not None
                _, discarded = split_retention_members(
                    command, transition, oriented_members
                )
                removed = self._context.execute(RemoveCommand(discarded))
                after = native_payload(
                    session.call("execute", {"command": "component.list", "params": {}})
                )
                transition, retention_feature = validate_split_retention(
                    command,
                    transition,
                    removed,
                    roles=oriented_members,
                    owner=0 if native_owner is None else native_owner,
                    live=live,
                    completed=self._context.completed_body_names,
                    before=fixed_owner_after,
                    after=after,
                )
                if retention_feature in features:
                    raise invalid_response("Repeated retention feature identity.")
                self._context.removed_body_names.add(discarded)
            identities = transition.identities
            if isinstance(command, RemoveCommand) and target is not None:
                self._context.removed_body_names.add(target)
            if isinstance(command, SheetPerforateCommand):
                self._sheets.verify_perforation(
                    command, transition.feature, perforation_before, target
                )
            if transition.owner_check is not None:
                assert native_owner is not None
                self._verify_native_body_owner(native_owner, transition.owner_check)
            if (
                native_owner is not None
                and step.extrusion is not None
                and step.extrusion.independent_text
            ):
                for body in identities:
                    self._verify_native_body_owner(native_owner, body)
            self.topology.verify_join(index, target)
            if transition.feature is not None and (
                (
                    not isinstance(command, (PatternCommand, FeatureMirrorCommand))
                    and not step.fixed_targets
                )
                or transition.feature not in operation_features
            ):
                operation_features.append(transition.feature)
            if retention_feature is not None:
                operation_features.append(retention_feature)
            if role_members is not None:
                positive, negative = role_members
                execution.record_roles(
                    (("positive", (positive,)), ("negative", (negative,))),
                    consumed=transition.consumed,
                )
            else:
                execution.record(
                    None if step.result_role == "none" else identities,
                    consumed=transition.consumed,
                    feature=None if named_binding is None else named_binding[1],
                )
            self.topology.commit(index, topology_observation)
            if named_binding is not None:
                if step.feature_suppressed:
                    suppressed_features.append(named_binding[0])
                if configuration_key is not None:
                    assert configuration_names is not None
                    configuration_names[configuration_key] = named_binding
            features.extend(operation_features)
            if step.material is not None or step.appearance is not None:
                if len(identities) != 1:
                    raise invalid_response("Presentation requires one observed body.")
                apply_presentation(
                    self._context.execute,
                    identities[0],
                    step.material,
                    step.appearance,
                )
            if self.topology.requires_profile_source(index):
                if not isinstance(command, ExtrudeCommand):
                    raise invalid_response("Expected original profile extrusion.")
                self.topology.observe_profiles(
                    index,
                    feature_identity(response, "Missing original extrusion identity."),
                    profile_curves,
                    profile_bindings,
                    identities,
                    command.direction,
                )
            self.topology.observe_named(
                index,
                source_sketch,
                source_bindings,
                identities,
                sheet=step.sheet is not None,
            )
        bodies = execution.final(tuple(roots))
        if native_owner is not None and any(step.sheet is not None for step in plan):
            for body in bodies:
                self._verify_native_body_owner(native_owner, body)
        for identity in suppressed_features:
            suppressed = self._context.execute(
                ConfigurationCommand(
                    "timeline.suppress", {"feature": identity, "suppressed": True}
                )
            )
            if (
                suppressed.get("feature") != identity
                or suppressed.get("suppressed") is not True
                or suppressed.get("failing")
            ):
                raise ForgeError(
                    "BACKEND_CONFIGURATION_FAILED",
                    "Initial feature suppression failed or broke a dependency.",
                    "backend_execution",
                    details={"response": suppressed},
                )
        return bodies, tuple(sketches), tuple(features)

    def _extent_plane(
        self, plane: Plane | ConstructionPlaneIR | None
    ) -> int | str | None:
        if plane is None:
            return None
        if isinstance(plane, Plane):
            return plane.value
        return self._context.plane_reference(plane)

    def _bind_plastic_floor(
        self, reference: Face, body: str, command: PlasticCommand
    ) -> PlasticCommand:
        """Bind the requested owner XY point to exact coplanar shell descendants."""
        session = self._context.session
        topology = native_payload(
            session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        name = shell_face_name(reference, self.topology.shell_faces)
        candidates = shell_descendants(reference, body, topology, name)
        height = candidates[0].point[2]
        if any(
            not math.isclose(face.point[2], height, abs_tol=1e-6, rel_tol=0)
            for face in candidates
        ):
            raise invalid_response("Shell floor descendants are not coplanar.")
        x, y, _ = command.position
        point = (x, y, height)
        picks = native_payload(
            session.call(
                "execute",
                {
                    "command": "view.pick",
                    "params": {
                        "rays": entry_rays(point, topology),
                        "bodies": [body],
                        "clouds": False,
                    },
                },
            )
        )
        selected = validate_entry(body, point, picks, topology)
        if selected not in {face.index for face in candidates}:
            raise ForgeError(
                "INVALID_PLASTIC_SUPPORT",
                "Boss point does not lie on the exact shell inner bottom.",
                "backend_execution",
            )
        return replace(command, position=point)

    def _available_body_name(
        self, authored: str, target: str | None, live: Set[str]
    ) -> str:
        # Explicit rename has no safe creation fallback. Choose a free physical
        # label; keep the authored name and all subsequent references in the IR.
        used = {
            name.casefold()
            for name in self._context.completed_body_names.union(
                self._context.removed_body_names, live
            )
            if name != target
        }
        physical = authored
        number = 2
        while physical.casefold() in used:
            suffix = f" ({number})"
            physical = authored[: 128 - len(suffix)].rstrip() + suffix
            number += 1
        return physical

    def _verify_native_body_owner(self, owner: int, body: str) -> None:
        # A fallback name is valid only when SolidCraft reports the new body
        # in the actual active definition, not an unrelated occurrence.
        result = native_payload(
            self._context.session.call(
                "execute", {"command": "component.list", "params": {}}
            )
        )
        verify_body_owner(result, owner, body)
