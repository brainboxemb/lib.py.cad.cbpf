"""Backend-neutral realization planning for a complete authored assembly."""

from dataclasses import dataclass

from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceIR,
    OccurrenceOperationIR,
    OccurrencePatternIR,
    OwnerObject,
    PlacementIR,
)
from cbpf.ir.pose import Pose
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class PlannedCopy:
    """One exact linked occurrence and its authored owner, without native IDs."""

    target: OccurrenceIR
    owner: ComponentIR | None


@dataclass(frozen=True)
class PlannedPlacement:
    """One absolute logical pose, retaining its original action when authored."""

    target: ComponentIR | OccurrenceIR
    pose: Pose
    action: PlacementIR | None = None


@dataclass(frozen=True)
class PlannedJoint:
    """A relationship and its pre-joint world poses and owner path."""

    action: JointIR
    owner_path: tuple[ComponentIR, ...]
    parent_pose: Pose
    child_pose: Pose


@dataclass(frozen=True)
class PlannedOccurrencePattern:
    """An ordered occurrence producer in its authored owner."""

    action: OccurrencePatternIR
    owner: ComponentIR | None


@dataclass(frozen=True)
class AssemblyPlan:
    """Separate linked-copy dependencies and authored placement realization."""

    copies: tuple[PlannedCopy, ...]
    placements: tuple[PlannedPlacement, ...]
    joints: tuple[PlannedJoint, ...] = ()
    patterns: tuple[PlannedOccurrencePattern, ...] = ()


def plan_assembly(objects: tuple[OwnerObject, ...]) -> AssemblyPlan:
    """Fold owner-local authored poses before any native realization occurs."""
    copies: list[PlannedCopy] = []
    placements: list[PlannedPlacement] = []
    patterns: list[PlannedOccurrencePattern] = []
    _collect_plan(objects, None, copies, placements, patterns)
    poses = {id(item.target): item.pose for item in placements}
    joints: list[PlannedJoint] = []
    _collect_joints(objects, (), Pose(), poses, joints)
    return AssemblyPlan(
        tuple(copies), tuple(placements), tuple(joints), tuple(patterns)
    )


def _collect_plan(
    objects: tuple[OwnerObject, ...],
    owner: ComponentIR | None,
    copies: list[PlannedCopy],
    placements: list[PlannedPlacement],
    patterns: list[PlannedOccurrencePattern],
) -> None:
    poses: dict[int, Pose] = {}
    explicit = {id(item.target) for item in objects if isinstance(item, PlacementIR)}
    for item in objects:
        if isinstance(item, ComponentIR):
            poses[id(item)] = Pose()
            _collect_plan(item.objects, item, copies, placements, patterns)
        elif isinstance(item, OccurrenceIR):
            # A linked copy inherits the logical source pose at this point,
            # independent of its later native creation or source movement.
            inherited = poses[id(item.source)] if item.inherit_pose else Pose()
            poses[id(item)] = inherited
            copies.append(PlannedCopy(item, owner))
            if id(item) not in explicit and inherited.matrix() != Pose().matrix():
                placements.append(PlannedPlacement(item, inherited))
        elif isinstance(item, PlacementIR):
            pose = poses[id(item.target)].apply(item)
            poses[id(item.target)] = pose
            placements.append(PlannedPlacement(item.target, pose, item))
        elif isinstance(item, OccurrencePatternIR):
            patterns.append(PlannedOccurrencePattern(item, owner))
        elif isinstance(item, OccurrenceOperationIR) and not isinstance(item, JointIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"No assembly plan for {type(item).__name__}.",
                "backend_translation",
            )


def _collect_joints(
    objects: tuple[OwnerObject, ...],
    path: tuple[ComponentIR, ...],
    owner_pose: Pose,
    poses: dict[int, Pose],
    joints: list[PlannedJoint],
) -> None:
    for obj in objects:
        if isinstance(obj, ComponentIR):
            _collect_joints(
                obj.objects,
                (*path, obj),
                owner_pose.compose(poses.get(id(obj), Pose())),
                poses,
                joints,
            )
        elif isinstance(obj, JointIR):
            joints.append(
                PlannedJoint(
                    obj,
                    path,
                    owner_pose.compose(poses.get(id(obj.parent), Pose())),
                    owner_pose.compose(poses.get(id(obj.child), Pose())),
                )
            )
