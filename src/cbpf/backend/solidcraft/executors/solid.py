"""Execute owner-local solid plans."""

from __future__ import annotations

import math
from collections.abc import Set
from dataclasses import replace
from typing import Any

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand
from cbpf.backend.solidcraft.commands.loft import LoftCommand
from cbpf.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.plastic import PlasticCommand
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
)
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.configuration import (
    ConfigurationCommand,
    record_suppressed_extrusion,
)
from cbpf.backend.solidcraft.edges import (
    generated_faces,
    observe_join_inputs,
    select_edges,
    select_operation_edges,
    select_provenance_edges,
    validate_join_result,
)
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.faces import NativeFace, select_face, shell_descendants
from cbpf.backend.solidcraft.hole_entry import entry_rays, validate_entry
from cbpf.backend.solidcraft.named_edges import (
    NamedPick,
    ObservedPick,
    bind_named_edges,
    observe_named_edges,
    profile_faces,
)
from cbpf.backend.solidcraft.presentation import apply_presentation
from cbpf.backend.solidcraft.results import (
    allocate_component_sheet_rule,
    feature_identity,
    has_direct_cut_feature_result,
    validate_new_sheet_rule,
    validate_sheet_perforation,
    validate_sheet_rule,
    validate_transition,
    verify_body_owner,
)
from cbpf.backend.solidcraft.shell_faces import (
    ShellFaceNames,
    observe_shell_faces,
    shell_face_name,
)
from cbpf.backend.solidcraft.translators import JoinEdgePlan, ShapeTranslator
from cbpf.ir.component import ComponentIR
from cbpf.ir.configuration import SuppressionSwitchIR
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.faces import CARDINAL_FACES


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
        self._shell_faces: dict[int, ShellFaceNames] = {}

    def execute(
        self,
        model: ModelIR,
        *,
        configuration_names: dict[int, tuple[int, str]] | None = None,
        owner: ComponentIR | None = None,
        native_owner: int | None = None,
        switch: SuppressionSwitchIR | None = None,
    ) -> tuple[tuple[str, ...], tuple[int, ...], tuple[int, ...]]:
        """Execute one local solid plan using existing body identity binding."""
        session = self._context.session
        plan, roots = self._shape_translator.plan_model(
            model, owner=owner, switch=switch
        )
        self._shell_faces.clear()
        if self._context.component_feature_names is not None:
            self._context.component_feature_names.clear()
        execution: BodyExecution[str, str] = BodyExecution()
        sketches: list[int] = []
        features: list[int] = []
        suppressed_features: list[int] = []
        required: dict[int, tuple[NamedPick, ...]] = {}
        named_observed: dict[int, dict[NamedPick, ObservedPick]] = {}
        operation_required = {
            source
            for step in plan
            for source in step.operation_sources
            if source is not None
        }
        operation_required.update(
            operand
            for step in plan
            for pair in step.face_pairs
            if pair is not None
            for operand in pair
            if isinstance(operand, int)
        )
        operation_faces: dict[int, frozenset[str]] = {}
        join_required: dict[int, list[JoinEdgePlan]] = {}
        join_observed: dict[JoinEdgePlan, tuple[str, str | None]] = {}
        for step in plan:
            for request in step.join_edges:
                if request is not None:
                    for join in request.joins:
                        requests = join_required.setdefault(join, [])
                        if request not in requests:
                            requests.append(request)
        for step in plan:
            if step.named_source is not None:
                current = required.get(step.named_source, ())
                required[step.named_source] = tuple(
                    dict.fromkeys((*current, *step.named_picks))
                )
        for index, step in enumerate(plan):
            source_bindings: dict[str, str] = {}
            source_sketch: int | None = None
            target = execution.operand(step.target)
            tool = execution.operand(step.tool)
            live = execution.live
            command = step.command.bind(target, tool)
            if isinstance(command, RenameBodyCommand) and native_owner is not None:
                command = replace(
                    command,
                    name=self._available_body_name(command.name, target, live),
                )
            join_requests = join_required.get(index, [])
            if join_requests:
                if (
                    not isinstance(command, CombineCommand)
                    or command.operation != "join"
                    or target is None
                    or tool is None
                ):
                    raise invalid_response("Missing independent join operands.")
                target_faces = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                tool_faces = native_payload(
                    session.call(
                        "execute", {"command": "model.faces", "params": {"body": tool}}
                    )
                )["faces"]
                for request in join_requests:
                    join_observed[request] = observe_join_inputs(
                        target_faces,
                        tool_faces,
                        request.faces[0],
                        request.faces[1],
                        join_observed.get(request),
                        select_tool=index == request.join,
                    )
            if step.attachment is not None:
                if not isinstance(command, AlignCommand) or target is None:
                    raise invalid_response("Expected one native attachment.")
                support = execution.operand(step.attachment.support)
                if support is None or support == target:
                    raise invalid_response(
                        "Expected a distinct live attachment support."
                    )
                child_face = self.resolve_face(step.attachment.child_face, target)
                support_face = self.resolve_face(step.attachment.target_face, support)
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
                hole_support = self.resolve_face(step.hole_face, target)
                sketch_id, point = self._sketches.create_hole_point(
                    hole_support, command, f"HolePoint{index + 1}"
                )
                sketches.append(sketch_id)
                command = command.bind_point(sketch_id, point)
            elif isinstance(command, HoleCommand) and command.direction is None:
                if target is None:
                    raise invalid_response("Missing absolute hole receiver.")
                self._validate_hole_entry(target, command)
            if step.sheet is not None:
                if not isinstance(command, SheetFlangeCommand):
                    raise invalid_response("Expected a sheet flange command.")
                rule = step.sheet.rule
                existing = native_payload(
                    session.call("execute", {"command": "sheet.rules", "params": {}})
                )
                if native_owner is not None:
                    rule = allocate_component_sheet_rule(rule, existing, native_owner)
                    command = replace(command, rule=rule.name)
                validate_new_sheet_rule(rule, existing)
                self._context.record(rule)
                response = native_payload(session.call("execute", rule.to_dict()))
                validate_sheet_rule(rule, response)
                chain = step.sheet.sketch.open_chain
                sketch_id, boundaries, _, _ = self._sketches.create(
                    step.sheet.sketch, require_single_profile=chain is None
                )
                sketches.append(sketch_id)
                sheet_curves: tuple[str, ...] = ()
                if chain is not None:
                    if len(boundaries) != 1 or len(boundaries[0]) != len(
                        chain.segments
                    ):
                        raise invalid_response("Invalid observed open chain.")
                    sheet_curves = boundaries[0]
                command = command.bind_sketch(sketch_id, sheet_curves)
            if step.sheet_continuation_sketch is not None:
                sketch = step.sheet_continuation_sketch
                if (
                    not isinstance(command, (SheetFoldCommand, SheetPathFlangeCommand))
                    or target is None
                    or sketch.open_chain is None
                ):
                    raise invalid_response("Expected one observed sheet continuation.")
                sketch_id, boundaries, _, _ = self._sketches.create(sketch)
                if len(boundaries) != 1 or len(boundaries[0]) != len(
                    sketch.open_chain.segments
                ):
                    raise invalid_response(
                        "Invalid observed sheet continuation curves."
                    )
                sketches.append(sketch_id)
                if isinstance(command, SheetFoldCommand):
                    if len(boundaries[0]) != 1:
                        raise invalid_response(
                            "Expected one observed straight fold curve."
                        )
                    command = command.bind_sketch(sketch_id, boundaries[0][0])
                else:
                    command = command.bind_sketch(sketch_id, boundaries[0])
            if step.extrusion is not None:
                if not isinstance(command, ExtrudeCommand):
                    raise invalid_response("Expected an extrusion command.")
                sketch = step.extrusion.sketch
                face = None
                if isinstance(sketch.plane, Face):
                    if target is None:
                        raise invalid_response("Missing observed face support body.")
                    face = self.resolve_face(sketch.plane, target)
                datum = step.extrusion.datum
                if datum is not None and datum.support is not None:
                    if target is None:
                        raise invalid_response("Missing observed datum support body.")
                    datum_face = self.resolve_face(datum.support, target)
                    datum.validate_support(datum_face)
                    if datum.attach_face:
                        face = datum_face
                sketch_id, curves, normal_sign, selected = self._sketches.create(
                    sketch,
                    face,
                    step.extrusion.pattern_selection,
                    source_bindings if index in required else None,
                    datum=datum,
                )
                source_sketch = sketch_id
                if command.through_all and normal_sign < 0:
                    command = replace(command, direction="positive")
                sketches.append(sketch_id)
                command = command.bind_sketch(
                    sketch_id,
                    selected or tuple(curves[i] for i in step.extrusion.selected),
                )
            if step.revolution is not None:
                if not isinstance(command, RevolveCommand):
                    raise invalid_response("Expected a revolve command.")
                sketch_id, _, _, _ = self._sketches.create(
                    step.revolution.sketch, require_single_profile=True
                )
                sketches.append(sketch_id)
                command = command.bind_sketch(sketch_id)
            if step.loft is not None:
                if not isinstance(command, LoftCommand):
                    raise invalid_response("Expected a loft command.")
                section_ids = []
                for section in step.loft.sections:
                    sketch_id, _, _, _ = self._sketches.create(
                        section, require_single_profile=True
                    )
                    section_ids.append(sketch_id)
                    sketches.append(sketch_id)
                command = command.bind_sections((section_ids[0], section_ids[1]))
            if isinstance(command, PatternCommand) and command.feature_sources:
                command = command.bind_features(
                    tuple(execution.feature(index) for index in command.feature_sources)
                )
            if step.pattern_path is not None:
                if not isinstance(command, PatternCommand):
                    raise invalid_response("Expected path pattern command.")
                path_id, boundaries, _, _ = self._sketches.create(step.pattern_path)
                if len(boundaries) != 1:
                    raise invalid_response("Expected one native path contour.")
                sketches.append(path_id)
                command = command.bind_path(path_id, boundaries[0])
            if (
                isinstance(command, EdgeModifierCommand)
                and command.selection.kind != "points"
            ):
                edges = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.edges", "params": {"body": target}},
                    )
                )
                faces = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                selected_edges: list[int] = []
                for member, picks, operation, pair, join_edge in zip(
                    command.selection.constituents(),
                    step.named_groups,
                    step.operation_sources,
                    step.face_pairs,
                    step.join_edges or (None,) * len(step.named_groups),
                    strict=True,
                ):
                    if join_edge is not None:
                        joined = validate_join_result(
                            join_observed[join_edge], edges["edges"], faces["faces"]
                        )
                        if joined is None:
                            raise invalid_response("Missing observed join edge.")
                        indices: tuple[int, ...] = (joined,)
                    elif member.kind == "pair" and any(
                        face not in CARDINAL_FACES for face in member.faces
                    ):
                        if target is None or step.edge_owner is None:
                            raise invalid_response("Missing shell edge receiver.")
                        selected_names: list[str] = []
                        for selector in member.faces:
                            face = self._select_face(
                                Face(step.edge_owner, selector), target, faces
                            )
                            if not face.exact or face.name is None:
                                raise invalid_response("Expected an exact shell face.")
                            selected_names.append(face.name)
                        indices = select_provenance_edges(
                            frozenset((selected_names[0],)),
                            frozenset((selected_names[1],)),
                            edges["edges"],
                            faces["faces"],
                        )
                        if len(indices) != 1:
                            raise invalid_response("Expected one exact shell edge.")
                    elif pair is not None:
                        profile_observations = (
                            named_observed[step.named_source]
                            if step.named_source is not None
                            else {}
                        )
                        first, second = (
                            operation_faces[operand]
                            if isinstance(operand, int)
                            else profile_faces(operand, profile_observations)
                            for operand in pair
                        )
                        indices = select_provenance_edges(
                            first, second, edges["edges"], faces["faces"]
                        )
                    elif operation is not None:
                        indices = select_operation_edges(
                            member,
                            operation_faces[operation],
                            edges["edges"],
                            faces["faces"],
                        )
                    elif picks:
                        assert step.named_source is not None
                        indices = bind_named_edges(
                            picks,
                            named_observed[step.named_source],
                            edges["edges"],
                            faces["faces"],
                            step.named_transforms,
                        )
                    else:
                        indices = select_edges(member, edges["edges"], faces["faces"])
                    selected_edges.extend(indices)
                command = command.bind_edges(tuple(dict.fromkeys(selected_edges)))
            shell_before = None
            if isinstance(command, ShellCommand):
                if target is None:
                    raise invalid_response("Missing shell target.")
                response = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                openings = [
                    select_face(reference, target, response)
                    for reference in command.openings
                ]
                names: list[str] = []
                for opening in openings:
                    if not opening.exact or not opening.name:
                        raise invalid_response(
                            "Shell requires exact native face names."
                        )
                    names.append(opening.name)
                command = command.bind_faces(tuple(names))
                shell_before = response
            if isinstance(command, EdgeModifierCommand) and command.name is not None:
                command = replace(
                    command, name=self._context.physical_feature_name(command.name)
                )
            before_faces = None
            if index in operation_required:
                before_faces = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
            perforation_before = None
            if isinstance(command, SheetPerforateCommand):
                if target is None:
                    raise invalid_response("Missing perforation target.")
                perforation_before = native_payload(
                    session.call(
                        "execute",
                        {
                            "command": "sheet.flat_pattern",
                            "params": {"body": target, "summary": True},
                        },
                    )
                )
            suppressed_transition = None
            if step.initially_suppressed:
                if not step.sheet_receiver or not isinstance(command, ExtrudeCommand):
                    raise invalid_response("Expected an optional direct sheet cut.")
                optional_name = self._context.physical_feature_name(
                    f"CBPF Optional Cut {command.sketch}"
                )
                response, suppressed_transition = record_suppressed_extrusion(
                    command, optional_name, self._context.execute, self._context.measure
                )
            else:
                self._context.record(command)
                response = native_payload(session.call("execute", command.to_dict()))
            shell_observation: tuple[int, ShellFaceNames] | None = None
            generated_observation: frozenset[str] | None = None
            named_binding: tuple[int, str] | None = None
            configuration_key: int | None = None
            operation_features: list[int] = []
            if step.shell is not None and shell_before is not None:
                identity = feature_identity(
                    response, "Missing native shell feature identity."
                )
                if target is None:
                    raise invalid_response("Missing native shell feature identity.")
                shell_after = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                shell_observation = (
                    id(step.shell),
                    observe_shell_faces(
                        step.shell, target, shell_before, shell_after, identity
                    ),
                )
            if before_faces is not None:
                identity = feature_identity(
                    response, "Missing named native operation identity."
                )
                after_faces = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                generated_observation = generated_faces(
                    before_faces, after_faces, identity
                )
            if (
                step.named_feature is not None
                or step.pattern_source
                or step.feature_target is not None
            ):
                identity = feature_identity(
                    response, "Missing named native feature identity."
                )
                if (
                    has_direct_cut_feature_result(command)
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
                    # Native FeatureResult already identifies the created cut.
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
                if (
                    step.extrusion is None
                    and step.revolution is None
                    and step.loft is None
                ):
                    operation_features.append(identity)
            if (
                step.extrusion is not None
                or step.revolution is not None
                or step.loft is not None
            ):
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
                join_required=bool(join_requests),
                sheet_history=step.sheet_receiver,
            )
            identities = transition.identities
            if isinstance(command, SheetPerforateCommand):
                if perforation_before is None or transition.feature is None:
                    raise invalid_response("Missing perforation transition evidence.")
                perforation_after = native_payload(
                    session.call(
                        "execute",
                        {
                            "command": "sheet.flat_pattern",
                            "params": {"body": target, "summary": True},
                        },
                    )
                )
                validate_sheet_perforation(
                    command, transition.feature, perforation_before, perforation_after
                )
            if transition.owner_check is not None:
                assert native_owner is not None
                self._verify_native_body_owner(native_owner, transition.owner_check)
            if join_requests:
                current_faces = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                current_edges: list[dict[str, Any]] = []
                if any(
                    join_observed[request][1] is not None for request in join_requests
                ):
                    current_edges = native_payload(
                        session.call(
                            "execute",
                            {"command": "model.edges", "params": {"body": target}},
                        )
                    )["edges"]
                for request in join_requests:
                    validate_join_result(
                        join_observed[request], current_edges, current_faces
                    )
            if transition.feature is not None:
                operation_features.append(transition.feature)
            execution.record(
                identities,
                consumed=transition.consumed,
                feature=None if named_binding is None else named_binding[1],
            )
            if shell_observation is not None:
                shell_id, shell_names = shell_observation
                self._shell_faces[shell_id] = shell_names
            if generated_observation is not None:
                operation_faces[index] = generated_observation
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
            if index in required:
                if source_sketch is None or len(identities) != 1:
                    raise invalid_response("Missing named extrusion source identity.")
                name = identities[0]
                sketch_data = native_payload(
                    session.call(
                        "execute",
                        {
                            "command": "sketch.inspect",
                            "params": {"sketch": source_sketch},
                        },
                    )
                )
                edge_data = native_payload(
                    session.call(
                        "execute", {"command": "model.edges", "params": {"body": name}}
                    )
                )
                face_data = native_payload(
                    session.call(
                        "execute", {"command": "model.faces", "params": {"body": name}}
                    )
                )
                named_observed[index] = observe_named_edges(
                    required[index],
                    source_bindings,
                    sketch_data,
                    edge_data["edges"],
                    face_data["faces"],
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

    def resolve_face(self, reference: Face, body: str) -> NativeFace:
        """Resolve a face on an already observed, live owner-local body."""
        response = native_payload(
            self._context.session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        return self._select_face(reference, body, response)

    def _select_face(
        self, reference: Face, body: str, response: dict[str, Any]
    ) -> NativeFace:
        """Reuse the current native topology when binding a face pair."""
        name = (
            None
            if reference.selector in CARDINAL_FACES
            else shell_face_name(reference, self._shell_faces)
        )
        return select_face(reference, body, response, exact_name=name)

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
        name = shell_face_name(reference, self._shell_faces)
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

    def _validate_hole_entry(self, body: str, hole: HoleCommand) -> None:
        """Observe actual entry membership without freezing native expressions."""
        session = self._context.session
        coordinates: list[float] = []
        for coordinate in hole.position:
            if isinstance(coordinate, str):
                evaluated = native_payload(
                    session.call(
                        "execute",
                        {
                            "command": "expr.evaluate",
                            "params": {"expression": coordinate, "kind": "length"},
                        },
                    )
                )
                value = evaluated.get("value")
                if evaluated.get("ok") is not True or evaluated.get("kind") != "length":
                    raise invalid_response("Cannot evaluate native entry expression.")
            else:
                value = coordinate
            if (
                not isinstance(value, (int, float))
                or isinstance(value, bool)
                or not math.isfinite(value)
            ):
                raise invalid_response("Invalid evaluated entry coordinate.")
            coordinates.append(float(value))
        point = (coordinates[0], coordinates[1], coordinates[2])
        topology = native_payload(
            session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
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
        validate_entry(body, point, picks, topology)

    def _available_body_name(
        self, authored: str, target: str | None, live: Set[str]
    ) -> str:
        # Explicit rename has no safe creation fallback. Choose a free physical
        # label; keep the authored name and all subsequent references in the IR.
        used = {
            name.casefold()
            for name in self._context.completed_body_names.union(live)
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
