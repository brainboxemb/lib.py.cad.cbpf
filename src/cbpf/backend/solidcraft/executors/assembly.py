"""Execute assembly definition and occurrence plans."""

from __future__ import annotations

import math
from dataclasses import replace
from typing import Any

from cbpf.backend import (
    ComponentResult,
    Design,
    OccurrencePatternResult,
    OccurrenceResult,
    PlacementResult,
)
from cbpf.backend.core.assembly import AssemblyPlan, plan_assembly
from cbpf.backend.solidcraft.assembly_ownership import (
    validate_occurrence_pattern_transition,
    verify_assembly_ownership,
)
from cbpf.backend.solidcraft.commands.component import (
    ActivateComponentCommand,
    CopyOccurrenceCommand,
    CreateComponentCommand,
    PlaceOccurrenceCommand,
)
from cbpf.backend.solidcraft.commands.pattern import OccurrencePatternCommand
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.executors.solid import SolidExecutor
from cbpf.backend.solidcraft.joints import realize_joint
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceIR,
    OccurrencePatternIR,
    PlacementIR,
)
from cbpf.ir.configuration import SuppressionSwitchIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.pose import Matrix4, Pose
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import Shape2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError


class AssemblyExecutor:
    """Realize definitions, linked occurrences and placement identities."""

    def __init__(
        self,
        context: ExecutionContext,
        translator: ShapeTranslator,
        solids: SolidExecutor,
        simulated: bool,
    ) -> None:
        """Bind the shared execution context and explicit solid dependency."""
        self._context = context
        self._shape_translator = translator
        self._solids = solids
        self._simulated = simulated
        self.instances: dict[int, tuple[int, int]] = {}

    def execute(
        self,
        model: ModelIR,
        execution_id: str,
        parent: int = 0,
        direct_bodies: list[str] | None = None,
        configuration_names: dict[int, tuple[int, str]] | None = None,
        owner: ComponentIR | None = None,
        native_instances: dict[int, tuple[int, int]] | None = None,
        switches: tuple[SuppressionSwitchIR, ...] = (),
    ) -> Design:
        """Realize all definitions before any linked copies or captured placements."""
        session = self._context.session
        root = native_instances is None
        plan = plan_assembly(model.objects) if root else None
        if native_instances is None:
            native_instances = {}
            self._context.component_feature_names = set()
        bodies: list[str] = []
        sketches: list[int | str] = []
        features: list[int | str] = []
        components: list[ComponentResult] = []
        occurrences: list[OccurrenceResult] = []
        placements: list[PlacementResult] = []
        patterns: list[OccurrencePatternResult] = []
        # Validate all solid plans before making any native edit.
        groups: list[
            tuple[
                ComponentIR
                | OccurrenceIR
                | OccurrencePatternIR
                | PlacementIR
                | JointIR
                | None,
                ModelIR | None,
            ]
        ] = []
        root_objects: list[Shape3DIR | SketchIR | Shape2DIR] = []
        for obj in model.objects:
            if isinstance(
                obj,
                (ComponentIR, OccurrenceIR, OccurrencePatternIR, PlacementIR, JointIR),
            ):
                if root_objects:
                    groups.append((None, ModelIR.for_local_plan(tuple(root_objects))))
                    root_objects = []
                groups.append(
                    (
                        obj,
                        ModelIR.for_local_plan(obj.objects)
                        if isinstance(obj, ComponentIR)
                        else None,
                    )
                )
            elif isinstance(obj, (Shape3DIR, SketchIR, Shape2DIR)):
                root_objects.append(obj)
            else:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    f"No assembly plan for {type(obj).__name__}.",
                    "backend_translation",
                )
        if root_objects:
            groups.append((None, ModelIR.for_local_plan(tuple(root_objects))))
        if parent == 0:
            self.validate_plans(model, switches=switches)
        for component, group in groups:
            if isinstance(
                component, (OccurrenceIR, OccurrencePatternIR, PlacementIR, JointIR)
            ):
                continue
            assert group is not None
            if component is not None:
                create = CreateComponentCommand(
                    component.name,
                    parent,
                    grounded=False if component.assembly else None,
                )
                self._context.record(create)
                observed = native_payload(session.call("execute", create.to_dict()))
                component_id = observed.get("component")
                occurrence_id = observed.get("occurrence")
                name = observed.get("name")
                grounded = observed.get("grounded")
                if (
                    type(component_id) is not int
                    or component_id <= 0
                    or type(occurrence_id) is not int
                    or occurrence_id <= 0
                    or observed.get("parent") != parent
                    or not isinstance(name, str)
                    or not name
                    or type(grounded) is not bool
                    or (component.assembly and grounded is not False)
                    or any(
                        item[0] == component_id or item[1] == occurrence_id
                        for item in native_instances.values()
                    )
                ):
                    raise invalid_response(
                        "Invalid native component or occurrence identity."
                    )
            if component is not None:
                assert isinstance(component_id, int)
                assert isinstance(occurrence_id, int)
                native_instances[id(component)] = (component_id, occurrence_id)
                child_bodies: list[str] = []
                nested = self.execute(
                    group,
                    execution_id,
                    component_id,
                    child_bodies,
                    configuration_names,
                    component,
                    native_instances,
                    switches,
                )
                local = nested.created_bodies
                owned = tuple(child_bodies)
                local_sketches = nested.created_sketches
                local_features = nested.created_features
                components.extend(nested.created_components)
            else:
                local, local_sketches, local_features = self._solids.execute(
                    group,
                    configuration_names=configuration_names,
                    owner=owner,
                    native_owner=parent if owner is not None else None,
                    switches=switches,
                )
                self._context.completed_body_names.update(local)
                owned = local
                if direct_bodies is not None:
                    direct_bodies.extend(local)
            bodies.extend(local)
            sketches.extend(local_sketches)
            features.extend(local_features)
            if component is not None:
                assert isinstance(component_id, int)
                assert isinstance(occurrence_id, int)
                assert isinstance(name, str)
                assert isinstance(grounded, bool)
                components.append(
                    ComponentResult(
                        component_id,
                        occurrence_id,
                        name,
                        owned,
                        grounded,
                        parent,
                        component.occurrence_name,
                    )
                )
                activate = ActivateComponentCommand(parent)
                self._context.record(activate)
                active = native_payload(session.call("execute", activate.to_dict()))
                if type(active.get("active")) is not int or active["active"] != parent:
                    raise invalid_response("Native parent activation failed.")
        if plan is not None:
            occurrences = self._realize_assembly_copies(plan, native_instances)
            if occurrences:
                self._verify_assembly_ownership(components, occurrences)
            for intent in plan.placements:
                occurrence = native_instances[id(intent.target)][1]
                translation = None
                action = intent.action
                if action is not None and resolve_parameters(intent.pose.position):
                    x, y, z = (native_scalar(value) for value in intent.pose.position)
                    translation = (x, y, z)
                observed_pose = self._place_occurrence(
                    occurrence, intent.pose, translation
                )
                if action is not None:
                    placements.append(PlacementResult(occurrence, observed_pose))
            if occurrences and plan.placements:
                self._verify_assembly_ownership(components, occurrences)
            joint_grounding: dict[int, bool] = {}
            for joint in plan.joints:
                realize_joint(joint, native_instances, self._context.execute)
                joint_grounding[native_instances[id(joint.action.parent)][1]] = True
                joint_grounding[native_instances[id(joint.action.child)][1]] = False
            if joint_grounding:
                components = [
                    replace(part, grounded=joint_grounding[part.occurrence])
                    if part.occurrence in joint_grounding
                    else part
                    for part in components
                ]
            for planned_pattern in plan.patterns:
                source_component, source_occurrence = native_instances[
                    id(planned_pattern.action.source)
                ]
                before = self._assembly_snapshot()
                verify_assembly_ownership(before, components, occurrences)
                command = OccurrencePatternCommand(
                    source_occurrence,
                    native_scalar(planned_pattern.action.count, ""),
                    native_scalar(planned_pattern.action.spacing),
                    planned_pattern.action.direction,
                )
                response = self._context.execute(command)
                after = self._assembly_snapshot()
                pattern = validate_occurrence_pattern_transition(
                    before,
                    after,
                    response,
                    component=source_component,
                    source=source_occurrence,
                    count=int(scalar_value(planned_pattern.action.count)),
                )
                patterns.append(pattern)
                verify_assembly_ownership(
                    after, components, occurrences, tuple(patterns)
                )
                features.append(pattern.feature)
        if root:
            self.instances = native_instances
        return Design(
            execution_id,
            "solidcraft",
            tuple(bodies),
            self._simulated,
            tuple(sketches),
            tuple(features),
            tuple(components),
            tuple(occurrences),
            tuple(placements),
            tuple(patterns),
        )

    def validate_plans(
        self,
        model: ModelIR,
        owner: ComponentIR | None = None,
        *,
        switches: tuple[SuppressionSwitchIR, ...] = (),
        _placement_poses: dict[int, Pose] | None = None,
    ) -> tuple[MaterialIR, ...]:
        """Validate each group and return the material assignments it will use."""
        materials: list[MaterialIR] = []
        if owner is None:
            self._shape_translator.validate_pattern_tool_uses(model)
            if model.configuration is not None:
                switches = model.configuration.switches
        if _placement_poses is None:
            plan = plan_assembly(model.objects)
            _placement_poses = {
                id(item.action): item.pose
                for item in plan.placements
                if item.action is not None
            }
            self._validate_occurrence_patterns(model, plan)
            for joint in plan.joints:
                if resolve_parameters(
                    (joint.parent_pose.position, joint.child_pose.position)
                ):
                    raise ForgeError(
                        "SYMBOLIC_JOINT_PLACEMENT_DEFERRED",
                        "Joint endpoints require fixed pre-joint placement.",
                        "backend_translation",
                    )
        roots: list[Shape3DIR | SketchIR | Shape2DIR] = []
        groups: list[ModelIR] = []
        placed: set[int] = set()
        symbolic: set[int] = set()
        for obj in model.objects:
            if isinstance(obj, OccurrenceIR):
                if obj.inherit_pose and id(obj.source) in symbolic:
                    raise ForgeError(
                        "SYMBOLIC_OCCURRENCE_COPY_DEFERRED",
                        "Copy before applying an editable occurrence placement.",
                        "backend_translation",
                    )
                if obj.inherit_pose and id(obj.source) in placed:
                    placed.add(id(obj))
            elif isinstance(obj, PlacementIR):
                key = id(obj.target)
                editable = bool(resolve_parameters(_placement_poses[id(obj)].position))
                if key in symbolic or (editable and key in placed):
                    raise ForgeError(
                        "SYMBOLIC_OCCURRENCE_PLACEMENT_DEFERRED",
                        "Editable translation requires a first identity placement.",
                        "backend_translation",
                    )
                if editable:
                    symbolic.add(key)
                placed.add(key)
            if isinstance(
                obj,
                (ComponentIR, OccurrenceIR, OccurrencePatternIR, PlacementIR, JointIR),
            ):
                if roots:
                    groups.append(ModelIR.for_local_plan(tuple(roots)))
                    roots = []
                if isinstance(obj, ComponentIR):
                    materials.extend(
                        self.validate_plans(
                            ModelIR.for_local_plan(obj.objects),
                            obj,
                            switches=switches,
                            _placement_poses=_placement_poses,
                        )
                    )
            elif isinstance(obj, (Shape3DIR, SketchIR, Shape2DIR)):
                roots.append(obj)
            else:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    f"No assembly plan for {type(obj).__name__}.",
                    "backend_translation",
                )
        if roots:
            groups.append(ModelIR.for_local_plan(tuple(roots)))
        self._shape_translator.validate_copy_groups(groups)
        for group in groups:
            commands, _ = self._shape_translator.plan_model(
                group, owner=owner, switches=switches
            )
            materials.extend(
                step.material for step in commands if step.material is not None
            )
        return tuple(materials)

    def _validate_occurrence_patterns(self, model: ModelIR, plan: AssemblyPlan) -> None:
        """Preflight the bounded exact first-root producer before any edits."""
        if not plan.patterns:
            return
        if (
            len(plan.patterns) != 1
            or plan.patterns[0].owner is not None
            or not isinstance(plan.patterns[0].action.source, ComponentIR)
            or plan.joints
            or any(
                item.action is not None and item.action.relative is not None
                for item in plan.placements
            )
            or model.configuration is not None
            or model.parameter_edits
            or model.exploded_views
            or model.drawings
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Occurrence pattern requires one terminal first-root source without joints, relative placement, or presentation actions.",
                "backend_translation",
            )
        pattern = plan.patterns[0].action
        native_scalar(pattern.count, "")
        native_scalar(pattern.spacing)

    def _realize_assembly_copies(
        self,
        plan: AssemblyPlan,
        native_instances: dict[int, tuple[int, int]],
    ) -> list[OccurrenceResult]:
        """Bind linked copies in dependency order after all definitions exist."""
        session = self._context.session
        occurrences: list[OccurrenceResult] = []
        for intent in plan.copies:
            target = intent.target
            source_component, source_occurrence = native_instances[id(target.source)]
            parent = (
                0 if intent.owner is None else native_instances[id(intent.owner)][0]
            )
            copy = CopyOccurrenceCommand(source_occurrence)
            self._context.record(copy)
            observed = native_payload(session.call("execute", copy.to_dict()))
            new_id = observed.get("occurrence")
            if (
                type(observed.get("component")) is not int
                or observed["component"] != source_component
                or type(new_id) is not int
                or new_id <= 0
                or any(new_id == item[1] for item in native_instances.values())
            ):
                raise invalid_response("Invalid linked occurrence identity.")
            assert isinstance(new_id, int)
            native_instances[id(target)] = (source_component, new_id)
            occurrences.append(
                OccurrenceResult(
                    source_component,
                    new_id,
                    source_occurrence,
                    parent,
                    target.name,
                )
            )
        return occurrences

    def _place_occurrence(
        self,
        occurrence: int,
        pose: Pose,
        translation: tuple[float | str, float | str, float | str] | None = None,
    ) -> Matrix4:
        """Capture a rigid pose and validate the native column-major response."""
        matrix = pose.matrix()
        command = PlaceOccurrenceCommand(occurrence, matrix, translation)
        self._context.record(command)
        observed = native_payload(
            self._context.session.call("execute", command.to_dict())
        )
        native = observed.get("transform")
        if (
            type(observed.get("occurrence")) is not int
            or observed["occurrence"] != occurrence
            or observed.get("pending") is not False
            or observed.get("reverted", False) is not False
            or not isinstance(native, list)
            or len(native) != 4
            or any(not isinstance(col, list) or len(col) != 4 for col in native)
        ):
            raise invalid_response("Invalid or uncaptured occurrence placement.")
        if any(
            type(value) not in (int, float) or not math.isfinite(value)
            for column in native
            for value in column
        ):
            raise invalid_response("Invalid occurrence transform values.")
        actual = tuple(tuple(float(native[j][i]) for j in range(4)) for i in range(4))
        if any(
            not math.isclose(actual[i][j], matrix[i][j], abs_tol=1e-8, rel_tol=1e-9)
            for i in range(4)
            for j in range(4)
        ):
            raise invalid_response("Native occurrence placement differs from request.")
        return actual

    def _verify_assembly_ownership(
        self,
        components: list[ComponentResult],
        copies: list[OccurrenceResult],
    ) -> None:
        verify_assembly_ownership(self._assembly_snapshot(), components, copies)

    def _assembly_snapshot(self) -> dict[str, Any]:
        """Observe the component tree independently of mutation replies."""
        return native_payload(
            self._context.session.call(
                "execute", {"command": "component.list", "params": {}}
            )
        )
