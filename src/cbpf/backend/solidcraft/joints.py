"""Realize and validate native revolute relationships after occurrence placement."""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Any

from cbpf.backend.core.assembly import PlannedJoint
from cbpf.backend.solidcraft.commands.command import Command
from cbpf.backend.solidcraft.commands.joint import (
    GroundOccurrenceCommand,
    InspectJointCommand,
    RevoluteJointCommand,
)
from cbpf.backend.solidcraft.executors.context import invalid_response
from cbpf.ir.component import joint_frame
from cbpf.ir.coordinates import rotate_vector
from cbpf.ir.pose import Pose
from cbpf.ir.scalar import scalar_value
from cbpf.shared.geometry.anchor_frame import AnchorFrame
from cbpf.shared.geometry.frame import Frame, add


def realize_joint(
    plan: PlannedJoint,
    instances: dict[int, tuple[int, int]],
    execute: Callable[[Command], dict[str, Any]],
) -> None:
    """Bind the exact occurrences, ground the parent and create a native joint."""
    joint = plan.action
    owner = tuple(instances[id(item)][1] for item in plan.owner_path)
    parent_component, parent = instances[id(joint.parent)]
    child_component, child = instances[id(joint.child)]
    parent_path = (*owner, parent)
    child_path = (*owner, child)
    for path, state in ((parent_path, True), (child_path, False)):
        observed = execute(GroundOccurrenceCommand(path, state))
        if (
            observed.get("occurrence") != path[-1]
            or observed.get("grounded") is not state
            or observed.get("errors") != []
            or observed.get("conflicts") != []
        ):
            raise invalid_response("Native joint grounding failed.")
    parent_anchor = joint_frame(joint.parent, joint.parent_anchor)
    child_anchor = joint_frame(joint.child, joint.child_anchor)
    command = RevoluteJointCommand(
        parent_path,
        child_path,
        _world_frame(parent_anchor, plan.parent_pose),
        _world_frame(child_anchor, plan.child_pose),
        joint.name,
        joint.value,
        joint.limits,
        joint.flip,
    )
    observed = execute(command)
    identity = observed.get("joint")
    if (
        type(identity) is not int
        or identity <= 0
        or observed.get("name") != joint.name
        or observed.get("errors") != []
        or observed.get("conflicts") != []
        or observed.get("warnings", [])
    ):
        raise invalid_response("Native revolute creation failed.")
    fixed = observed.get("fixed")
    dofs = observed.get("dof")
    if (
        not isinstance(fixed, list)
        or parent not in fixed
        or child in fixed
        or not isinstance(dofs, list)
        or not any(
            isinstance(item, dict)
            and item.get("occurrence") == child
            and item.get("dof") == 1
            for item in dofs
        )
    ):
        raise invalid_response("Expected a fixed parent and one moving angular DOF.")
    actual = execute(InspectJointCommand(identity)).get("joints")
    if not isinstance(actual, list) or len(actual) != 1:
        raise invalid_response("Missing exact native joint inspection.")
    item = actual[0]
    if (
        not isinstance(item, dict)
        or item.get("id") != identity
        or item.get("type") != "revolute"
        or item.get("name") != joint.name
        or item.get("flip") is not joint.flip
        or item.get("suppressed") is not False
        or item.get("errors") != []
        or item.get("conflicts") != []
        or item.get("dofs") != ["angle"]
    ):
        raise invalid_response("Invalid observed native revolute joint.")
    values = item.get("values")
    if not isinstance(values, list) or len(values) != 1:
        raise invalid_response("Expected one native angular coordinate.")
    value = values[0]
    if (
        not isinstance(value, dict)
        or value.get("name") != "angle"
        or value.get("unit") != "deg"
        or not _near(value.get("value"), joint.value)
        or value.get("limits")
        != (list(joint.limits) if joint.limits is not None else None)
    ):
        raise invalid_response("Native revolute value or limits differ from intent.")
    for key, occurrence, component, anchor in (
        ("a", parent, parent_component, parent_anchor),
        ("b", child, child_component, child_anchor),
    ):
        side = item.get(key)
        if (
            not isinstance(side, dict)
            or side.get("occurrence") != occurrence
            or side.get("component") != component
            or side.get("resolves") is not True
        ):
            raise invalid_response("Native joint endpoint differs from intent.")
        snap = side.get("snap")
        if (
            not isinstance(snap, dict)
            or not _vector_near(snap.get("point", snap.get("origin")), anchor.origin)
            or not _vector_near(snap.get("z"), anchor.z)
            or not _vector_near(snap.get("x"), anchor.x)
        ):
            raise invalid_response("Native joint lost its exact local frame.")


def _world_frame(anchor: AnchorFrame, pose: Pose) -> Frame:
    local = anchor.to_frame()
    px, py, pz = (scalar_value(value) for value in pose.position)
    return Frame(
        add((px, py, pz), rotate_vector(pose.rotation, local.point)),
        rotate_vector(pose.rotation, local.x),
        rotate_vector(pose.rotation, local.y),
        rotate_vector(pose.rotation, local.z),
    )


def _near(actual: object, expected: float) -> bool:
    return (
        isinstance(actual, (int, float))
        and not isinstance(actual, bool)
        and math.isclose(actual, expected, abs_tol=1e-8, rel_tol=1e-9)
    )


def _vector_near(actual: object, expected: tuple[float, float, float]) -> bool:
    return (
        isinstance(actual, list)
        and len(actual) == 3
        and all(
            _near(value, reference)
            for value, reference in zip(actual, expected, strict=True)
        )
    )
