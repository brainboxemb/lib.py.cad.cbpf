"""Backend-neutral placement planning for a complete authored assembly."""

from dataclasses import dataclass

from forge.ir.component import ComponentIR, OccurrenceIR, OwnerObject, PlacementIR
from forge.ir.pose import Pose


@dataclass(frozen=True)
class PlannedPlacement:
    """One absolute logical pose, retaining its original action when authored."""

    target: ComponentIR | OccurrenceIR
    pose: Pose
    action: PlacementIR | None = None


def plan_assembly_placements(
    objects: tuple[OwnerObject, ...],
) -> tuple[PlannedPlacement, ...]:
    """Fold owner-local authored poses before any native realization occurs."""
    placements: list[PlannedPlacement] = []
    _collect_placements(objects, placements)
    return tuple(placements)


def _collect_placements(
    objects: tuple[OwnerObject, ...], placements: list[PlannedPlacement]
) -> None:
    poses: dict[int, Pose] = {}
    explicit = {id(item.target) for item in objects if isinstance(item, PlacementIR)}
    for item in objects:
        if isinstance(item, ComponentIR):
            poses[id(item)] = Pose()
            _collect_placements(item.objects, placements)
        elif isinstance(item, OccurrenceIR):
            # A linked copy inherits the logical source pose at this point,
            # independent of its later native creation or source movement.
            inherited = poses[id(item.source)]
            poses[id(item)] = inherited
            if id(item) not in explicit and inherited != Pose():
                placements.append(PlannedPlacement(item, inherited))
        elif isinstance(item, PlacementIR):
            pose = poses[id(item.target)].apply(item)
            poses[id(item.target)] = pose
            placements.append(PlannedPlacement(item.target, pose, item))
