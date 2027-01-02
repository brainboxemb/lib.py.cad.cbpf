"""Resolve demanded topology and own execution-local native provenance."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Any

from cbpf.backend.solidcraft.commands import CombineCommand, Command
from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetEdgeFlangeCommand,
    SheetHemCommand,
)
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.edges import (
    generated_faces,
    mirrored_faces,
    observe_join_inputs,
    observe_profile_group,
    select_edges,
    select_operation_edges,
    select_profile_group_edges,
    select_provenance_edges,
    select_sheet_edge_points,
    validate_join_result,
    verify_profile_chain,
)
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.faces import (
    NativeFace,
    select_face,
    select_named_planar_face,
)
from cbpf.backend.solidcraft.named_edges import (
    NamedPick,
    ObservedPick,
    bind_named_edges,
    observe_named_edges,
    profile_faces,
)
from cbpf.backend.solidcraft.results import feature_identity
from cbpf.backend.solidcraft.shell_faces import (
    ShellFaceNames,
    observe_shell_faces,
    shell_face_name,
)
from cbpf.backend.solidcraft.translators.plan import (
    JoinEdgePlan,
    PlannedCommand,
    ProfileGroupPlan,
)
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges
from cbpf.shared.geometry.faces import CARDINAL_FACES


@dataclass(frozen=True)
class TopologyObservation:
    """Stage exact post-operation evidence until the body transition commits."""

    shell: tuple[int, ShellFaceNames] | None = None
    generated: frozenset[str] | None = None


class TopologyExecutor:
    """Own demand maps and native face/edge provenance for one solid plan."""

    def __init__(self, context: ExecutionContext) -> None:
        """Bind the native context and initialize the empty topology scope."""
        self._context = context
        self.shell_faces: dict[int, ShellFaceNames] = {}
        self.begin([])

    def begin(self, plan: list[PlannedCommand]) -> None:
        """Reset the owner-local topology and collect only demanded observations."""
        self.shell_faces.clear()
        self._required: dict[int, tuple[NamedPick, ...]] = {}
        self._named_observed: dict[int, dict[NamedPick, ObservedPick]] = {}
        self._operation_required = {
            source
            for step in plan
            for source in step.operation_sources
            if source is not None
        }
        self._operation_required.update(
            operand
            for step in plan
            for pair in step.face_pairs
            if pair is not None
            for operand in pair
            if isinstance(operand, int)
        )
        self._repeat_sources: dict[int, int] = {}
        for step in plan:
            if not step.operation_repeats:
                continue
            for source, repeats in zip(
                step.operation_sources, step.operation_repeats, strict=True
            ):
                if source is not None:
                    for repeat in repeats:
                        previous = self._repeat_sources.setdefault(repeat, source)
                        if previous != source:
                            raise invalid_response("Conflicting repeat face source.")
        self._operation_required.update(self._repeat_sources)
        self._profile_required: dict[int, set[ProfileGroupPlan]] = {}
        self._profile_observed: dict[
            ProfileGroupPlan, tuple[frozenset[str], frozenset[str], frozenset[str]]
        ] = {}
        self._profile_coverage: tuple[str, ...] = ()
        for step in plan:
            for group in step.profile_groups:
                for item in group:
                    self._profile_required.setdefault(item.source, set()).add(item)
        self._operation_faces: dict[int, frozenset[str]] = {}
        self._joined_extrusions = {
            index
            for index in self._operation_required
            if plan[index].extrusion is not None
            and getattr(plan[index].command, "operation", None) == "join"
        }
        self._join_required: dict[int, list[JoinEdgePlan]] = {}
        self._join_observed: dict[JoinEdgePlan, tuple[str, str | None]] = {}
        for step in plan:
            for request in step.join_edges:
                if request is not None:
                    for join in request.joins:
                        requests = self._join_required.setdefault(join, [])
                        if request not in requests:
                            requests.append(request)
        for step in plan:
            if step.named_source is not None:
                current = self._required.get(step.named_source, ())
                self._required[step.named_source] = tuple(
                    dict.fromkeys((*current, *step.named_picks))
                )

    def requires_profile_source(self, index: int) -> bool:
        """Check whether later selection needs original sketch curve groups."""
        return index in self._profile_required

    def observe_profiles(
        self,
        index: int,
        feature: int | None,
        curves: tuple[tuple[str, ...], ...],
        bindings: dict[tuple[int, str], str],
        identities: tuple[str, ...],
        direction: str,
    ) -> None:
        """Capture the requested entity groups on the evaluated extrusion."""
        if index not in self._profile_required:
            return
        if feature is None or len(identities) != 1:
            raise invalid_response("Missing original profile result.")
        body = identities[0]
        data = native_payload(
            self._context.session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        if data.get("body") != body:
            raise invalid_response("Missing exact profile receiver.")
        for group in self._profile_required[index]:
            if not 0 <= group.entity < len(curves):
                raise invalid_response("Missing observed profile entity.")
            selected = curves[group.entity]
            if group.segment is not None:
                curve = bindings.get((group.entity, group.segment))
                if curve not in selected:
                    raise invalid_response("Missing observed profile segment.")
                selected = (curve,)
            self._profile_observed[group] = observe_profile_group(
                feature, selected, data["faces"], direction
            )

    def requires_named_source(self, index: int) -> bool:
        """Return whether an extrusion must supply named profile provenance."""
        return index in self._required

    def prepare_join(
        self, index: int, command: Command, target: str | None, tool: str | None
    ) -> bool:
        """Observe exact join inputs only where a later selector requires them."""
        session = self._context.session
        join_requests = self._join_required.get(index, [])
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
                self._join_observed[request] = observe_join_inputs(
                    target_faces,
                    tool_faces,
                    request.faces[0],
                    request.faces[1],
                    self._join_observed.get(request),
                    select_tool=index == request.join,
                )
        return bool(join_requests)

    def bind_scale_vertex(
        self, command: ScaleCommand, target: str | None
    ) -> ScaleCommand:
        """Observe the three incident edges of the exact live receiver."""
        if target is None or command.body_name != target or command.origin is None:
            raise invalid_response("Missing exact Scale vertex receiver.")
        edges = native_payload(
            self._context.session.call(
                "execute", {"command": "model.edges", "params": {"body": target}}
            )
        )
        return replace(
            command, vertex_edges=scale_vertex_edges(edges, target, command.origin)
        )

    def bind_edges(
        self, step: PlannedCommand, command: EdgeModifierCommand, target: str | None
    ) -> tuple[EdgeModifierCommand, dict[str, Any]]:
        """Bind semantic edges and return the same pre-mutation face response."""
        session = self._context.session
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
        self._profile_coverage = ()
        selected_edges: list[int] = []
        for member, picks, operation, pair, join_edge, repeats, profile_group in zip(
            command.selection.constituents(),
            step.named_groups,
            step.operation_sources,
            step.face_pairs,
            step.join_edges or (None,) * len(step.named_groups),
            step.operation_repeats or ((),) * len(step.named_groups),
            step.profile_groups or ((),) * len(step.named_groups),
            strict=True,
        ):
            if profile_group:
                observed = [self._profile_observed[group] for group in profile_group]
                if member.kind == "profile_between":
                    indices, coverage = select_profile_group_edges(
                        observed[0][0],
                        observed[1][0],
                        edges["edges"],
                        faces["faces"],
                        tangent_chain=command.tangent_chain
                        and command.kind == "fillet",
                    )
                    self._profile_coverage += coverage
                else:
                    group_indices: list[int] = []
                    for sides, upper, lower in observed:
                        caps = (
                            upper | lower
                            if member.sides == "both"
                            else upper
                            if member.sides == "top"
                            else lower
                        )
                        bound, coverage = select_profile_group_edges(
                            sides,
                            caps,
                            edges["edges"],
                            faces["faces"],
                            tangent_chain=command.tangent_chain
                            and command.kind == "fillet",
                        )
                        group_indices.extend(bound)
                        self._profile_coverage += coverage
                    indices = tuple(group_indices)
            elif join_edge is not None:
                joined = validate_join_result(
                    self._join_observed[join_edge], edges["edges"], faces["faces"]
                )
                if joined is None:
                    raise invalid_response("Missing observed join edge.")
                indices = (joined,)
            elif member.kind == "pair" and any(
                face not in CARDINAL_FACES for face in member.faces
            ):
                if target is None or step.edge_owner is None:
                    raise invalid_response("Missing shell edge receiver.")
                selected_names: list[str] = []
                for selector in member.faces:
                    face = self.select_face(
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
                    self._named_observed[step.named_source]
                    if step.named_source is not None
                    else {}
                )
                first, second = (
                    self._operation_faces[operand]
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
                    frozenset().union(
                        *(
                            self._operation_faces[index]
                            for index in (operation, *repeats)
                        )
                    ),
                    edges["edges"],
                    faces["faces"],
                    joined_extrusion=operation in self._joined_extrusions,
                )
            elif picks:
                assert step.named_source is not None
                indices = bind_named_edges(
                    picks,
                    self._named_observed[step.named_source],
                    edges["edges"],
                    faces["faces"],
                    step.named_transforms,
                )
            else:
                indices = select_edges(member, edges["edges"], faces["faces"])
            selected_edges.extend(indices)
        return command.bind_edges(tuple(dict.fromkeys(selected_edges))), faces

    def bind_sheet_edges(
        self,
        command: SheetEdgeFlangeCommand | SheetHemCommand,
        target: str | None,
        step: PlannedCommand | None = None,
    ) -> SheetEdgeFlangeCommand | SheetHemCommand:
        """Resolve sheet boundary intent on the same live topology owner."""
        if target is None or command.body != target:
            raise invalid_response("Missing exact sheet edge receiver.")
        if not isinstance(command.edges, Edges):
            return command
        session = self._context.session
        edges = native_payload(
            session.call(
                "execute", {"command": "model.edges", "params": {"body": target}}
            )
        )
        faces = native_payload(
            session.call(
                "execute", {"command": "model.faces", "params": {"body": target}}
            )
        )
        if (
            edges.get("body") != target
            or faces.get("body") != target
            or not isinstance(edges.get("edges"), list)
            or not isinstance(faces.get("faces"), list)
        ):
            raise invalid_response("Expected topology of the exact sheet receiver.")
        groups: tuple[tuple[str, ...], ...] = ()
        if step is not None and step.named_source is not None:
            observed = self._named_observed.get(step.named_source, {})
            if any(
                pick not in observed or observed[pick].edge_name is None
                for pick in step.named_picks
            ):
                raise invalid_response("Missing exact named sheet source edge.")
            groups = tuple(
                tuple(str(observed[pick].edge_name) for pick in group)
                for group in step.named_groups
            )
        points = select_sheet_edge_points(
            command.edges, edges["edges"], faces["faces"], groups
        )
        return replace(command, edges=points)

    def bind_shell(
        self, command: ShellCommand, target: str | None
    ) -> tuple[ShellCommand, dict[str, Any]]:
        """Bind exact shell openings and retain the independent prior topology."""
        session = self._context.session
        if target is None:
            raise invalid_response("Missing shell target.")
        response = native_payload(
            session.call(
                "execute",
                {"command": "model.faces", "params": {"body": target}},
            )
        )
        openings = [
            select_face(reference, target, response) for reference in command.openings
        ]
        names: list[str] = []
        for opening in openings:
            if not opening.exact or not opening.name:
                raise invalid_response("Shell requires exact native face names.")
            names.append(opening.name)
        return command.bind_faces(tuple(names)), response

    def bind_draft(
        self, command: DraftCommand, target: str | None, step: PlannedCommand
    ) -> tuple[DraftCommand, dict[str, Any]]:
        """Resolve the actual distinct selected planar faces on one body."""
        if target is None:
            raise invalid_response("Missing Draft target.")
        response = native_payload(
            self._context.session.call(
                "execute",
                {"command": "model.faces", "params": {"body": target}},
            )
        )
        names: list[str] = []
        for reference in command.selection:
            if isinstance(reference, str):
                if step.named_source is None or step.named_source != step.target:
                    raise invalid_response("Missing exact Draft extrusion provenance.")
                observed = self._named_observed.get(step.named_source, {})
                (name,) = profile_faces(reference, observed)
                selected = select_named_planar_face(name, target, response)
            else:
                selected = select_face(reference, target, response)
            if not selected.exact or not selected.name:
                raise invalid_response("Draft requires exact observed face names.")
            if selected.name in names:
                raise ForgeError(
                    "INVALID_DRAFT",
                    "Draft selections resolve to the same actual face.",
                    "backend_execution",
                )
            names.append(selected.name)
        return command.bind_faces(tuple(names)), response

    def before_operation(
        self,
        index: int,
        target: str | None,
        bound_faces: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]] | None:
        """Use the current binding observation or query demanded prior faces."""
        if index not in self._operation_required:
            return None
        if bound_faces is None:
            bound_faces = native_payload(
                self._context.session.call(
                    "execute",
                    {"command": "model.faces", "params": {"body": target}},
                )
            )
        elif target is None or bound_faces.get("body") != target:
            raise invalid_response("Expected prior topology of the exact receiver.")
        return bound_faces["faces"]

    def observe_transition(
        self,
        index: int,
        step: PlannedCommand,
        target: str | None,
        response: dict[str, Any],
        shell_before: dict[str, Any] | None,
        before_faces: list[dict[str, Any]] | None,
    ) -> TopologyObservation:
        """Stage observed shell and operation lineage before body ledger commit."""
        session = self._context.session
        shell_observation: tuple[int, ShellFaceNames] | None = None
        generated_observation: frozenset[str] | None = None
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
        if self._profile_coverage:
            identity = feature_identity(response, "Missing profile blend identity.")
            after = native_payload(
                session.call(
                    "execute", {"command": "model.faces", "params": {"body": target}}
                )
            )
            verify_profile_chain(identity, self._profile_coverage, after["faces"])
            self._profile_coverage = ()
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
            source = self._repeat_sources.get(index)
            if source is not None:
                generated_observation = mirrored_faces(
                    before_faces, after_faces, identity, self._operation_faces[source]
                )
            else:
                generated_observation = generated_faces(
                    before_faces, after_faces, identity
                )
        return TopologyObservation(shell_observation, generated_observation)

    def verify_join(self, index: int, target: str | None) -> None:
        """Verify the demanded join boundary after the native operation."""
        session = self._context.session
        join_requests = self._join_required.get(index, [])
        if join_requests:
            current_faces = native_payload(
                session.call(
                    "execute",
                    {"command": "model.faces", "params": {"body": target}},
                )
            )["faces"]
            current_edges: list[dict[str, Any]] = []
            if any(
                self._join_observed[request][1] is not None for request in join_requests
            ):
                current_edges = native_payload(
                    session.call(
                        "execute",
                        {"command": "model.edges", "params": {"body": target}},
                    )
                )["edges"]
            for request in join_requests:
                validate_join_result(
                    self._join_observed[request], current_edges, current_faces
                )

    def commit(self, index: int, observation: TopologyObservation) -> None:
        """Retain staged topology after the corresponding body transition."""
        shell_observation, generated_observation = (
            observation.shell,
            observation.generated,
        )
        if shell_observation is not None:
            shell_id, shell_names = shell_observation
            self.shell_faces[shell_id] = shell_names
        if generated_observation is not None:
            self._operation_faces[index] = generated_observation

    def observe_named(
        self,
        index: int,
        source_sketch: int | None,
        source_bindings: dict[str, str],
        identities: tuple[str, ...],
        *,
        sheet: bool = False,
    ) -> None:
        """Capture exact profile boundaries for demanded downstream selectors."""
        session = self._context.session
        if index in self._required:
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
            if sheet and (
                sketch_data.get("id") != source_sketch
                or edge_data.get("body") != name
                or face_data.get("body") != name
            ):
                raise invalid_response("Missing exact named sheet base topology.")
            self._named_observed[index] = observe_named_edges(
                self._required[index],
                source_bindings,
                sketch_data,
                edge_data["edges"],
                face_data["faces"],
            )

    def resolve_face(self, reference: Face, body: str) -> NativeFace:
        """Resolve a face on an already observed, live owner-local body."""
        response = native_payload(
            self._context.session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        return self.select_face(reference, body, response)

    def select_face(
        self, reference: Face, body: str, response: dict[str, Any]
    ) -> NativeFace:
        """Reuse the current native topology when binding a face pair."""
        name = (
            None
            if reference.selector in CARDINAL_FACES
            else shell_face_name(reference, self.shell_faces)
        )
        return select_face(reference, body, response, exact_name=name)


def scale_vertex_edges(
    response: dict[str, Any], target: str, point: tuple[float, float, float]
) -> tuple[str, ...]:
    """Bind a unique material vertex without falling back to XYZ selection."""
    if (
        response.get("body") != target
        or not isinstance(response.get("edges"), list)
        or not all(math.isfinite(value) for value in point)
    ):
        raise invalid_response("Invalid Scale vertex topology.")
    names: set[str] = set()
    incident = []
    for edge in response["edges"]:
        if not isinstance(edge, dict):
            raise invalid_response("Invalid Scale vertex edge.")
        name = edge.get("name")
        if not isinstance(name, str) or not name or name in names:
            raise invalid_response("Missing or repeated Scale vertex edge name.")
        names.add(name)
        matches = 0
        for key in ("start", "end"):
            endpoint = edge.get(key)
            if (
                not isinstance(endpoint, (list, tuple))
                or len(endpoint) != 3
                or not all(
                    isinstance(value, (int, float))
                    and not isinstance(value, bool)
                    and math.isfinite(value)
                    for value in endpoint
                )
            ):
                raise invalid_response("Invalid Scale vertex edge endpoint.")
            if math.dist(endpoint, point) <= 1e-5:
                matches += 1
        if matches > 1:
            raise invalid_response("Ambiguous Scale vertex edge endpoints.")
        if matches:
            incident.append(name)
    if len(incident) != 3:
        raise invalid_response("Scale vertex requires exactly three incident edges.")
    return tuple(incident)
