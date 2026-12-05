"""Backend-neutral realization planning for a complete authored assembly."""

from dataclasses import dataclass

from forge.ir.component import ComponentIR, OccurrenceIR, OwnerObject, PlacementIR
from forge.ir.pose import Pose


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
class AssemblyPlan:
    """Separate linked-copy dependencies and authored placement realization."""

    copies: tuple[PlannedCopy, ...]
    placements: tuple[PlannedPlacement, ...]


def plan_assembly(objects: tuple[OwnerObject, ...]) -> AssemblyPlan:
    """Fold owner-local authored poses before any native realization occurs."""
    copies: list[PlannedCopy] = []
    placements: list[PlannedPlacement] = []
    _collect_plan(objects, None, copies, placements)
    return AssemblyPlan(tuple(copies), tuple(placements))


def _collect_plan(
    objects: tuple[OwnerObject, ...],
    owner: ComponentIR | None,
    copies: list[PlannedCopy],
    placements: list[PlannedPlacement],
) -> None:
    poses: dict[int, Pose] = {}
    explicit = {id(item.target) for item in objects if isinstance(item, PlacementIR)}
    for item in objects:
        if isinstance(item, ComponentIR):
            poses[id(item)] = Pose()
            _collect_plan(item.objects, item, copies, placements)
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
