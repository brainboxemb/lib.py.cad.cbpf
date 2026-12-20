"""Typed occurrence placement, datum and joint construction."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from cbpf.frontend.authoring import (
    active_owner_roots,
    register,
    register_placement,
    require_copy_source,
)
from cbpf.frontend.construction.sketch import active_sketch
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceDatum,
    OccurrenceIR,
    PlacementIR,
    RelativePlacementIR,
    definition_of,
    validate_owner,
)
from cbpf.ir.shape import Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.anchor_frame import AnchorFrame, invalid_joint
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.frontend.components.component import Component, Occurrence, _Placement


def attach_occurrence(
    moving: _Placement,
    target: Component | Occurrence,
    parent: str | AnchorFrame,
    child: str | AnchorFrame,
    kind: str,
    value: float,
    limits: tuple[float, float] | None,
    flip: bool,
    name: str,
) -> None:
    """Author a revolute joint between exact sibling endpoints."""
    from cbpf.frontend.components.component import (
        Component,
        Occurrence,
        ordered_occurrence_roots,
    )

    if active_sketch() is not None or not isinstance(target, (Component, Occurrence)):
        raise invalid_joint("Attach completed sibling occurrences outside a Sketch.")
    if kind != "revolute":
        raise invalid_joint("Only explicit revolute attachment is currently supported.")
    require_copy_source(target)
    require_copy_source(moving)
    joint = JointIR(
        target.to_ir(), moving.to_ir(), parent, child, name, value, limits, flip
    )
    validate_owner((*ordered_occurrence_roots(active_owner_roots()), joint))
    register(joint)


def occurrence_datum(
    path: tuple[ComponentIR | OccurrenceIR, ...], anchor: Anchor, body: str | None
) -> OccurrenceDatum:
    """Resolve one exact authored datum on a completed occurrence."""
    candidates = [
        item
        for item in definition_of(path[-1]).objects
        if isinstance(item, Shape3DIR) and (body is None or item.name == body)
    ]
    if len(candidates) != 1:
        raise ForgeError(
            "INVALID_OCCURRENCE_DATUM",
            f"Expected one final body for the datum; found {len(candidates)}.",
            "model_definition",
        )
    return OccurrenceDatum(path, candidates[0], anchor)


def relative_place(
    receiver: _Placement,
    mode: str,
    support: OccurrenceDatum,
    child: OccurrenceDatum | None,
    x: Scalar = 0,
    y: Scalar = 0,
) -> None:
    """Author relative placement using the exact occurrence datums."""
    from cbpf.frontend.components.component import ordered_occurrence_roots

    if mode == "on" and child is None:
        child = receiver.datum(Anchor.BOTTOM)
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Place occurrences outside a Sketch.",
            "model_definition",
        )
    require_copy_source(receiver)
    relative = RelativePlacementIR(
        mode,
        support,
        cast(OccurrenceDatum, child),
        (dimension_value(x), dimension_value(y)),
    )
    if relative.child.path[0] is not receiver.to_ir():
        raise ForgeError(
            "INVALID_OCCURRENCE_DATUM",
            "Child datum must belong to the receiving occurrence.",
            "model_definition",
        )
    require_before_pattern(receiver.to_ir(), "Place")
    action = PlacementIR(receiver.to_ir(), mode, relative=relative)
    validate_owner((*ordered_occurrence_roots(active_owner_roots()), action))
    register_placement(receiver, action)


def place_occurrence(
    target: _Placement,
    operation: str,
    xyz: tuple[Scalar, Scalar, Scalar],
    rotation: tuple[float, float, float] | None = None,
) -> None:
    """Retain one ordered placement action on the exact receiver."""
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Place occurrences outside a Sketch.",
            "model_definition",
        )
    x, y, z = (dimension_value(value) for value in xyz)
    orientation = None
    if rotation is not None:
        if not isinstance(rotation, tuple) or len(rotation) != 3:
            raise ForgeError(
                "INVALID_PLACEMENT",
                "Rotation must be an XYZ degree tuple.",
                "model_definition",
            )
        vector = Vector(*rotation)
        orientation = (vector.x, vector.y, vector.z)
    intent = target.to_ir()
    require_before_pattern(intent, "Place")
    action = PlacementIR(intent, operation, (x, y, z), orientation)
    register_placement(target, action)


def require_before_pattern(source: ComponentIR | OccurrenceIR, operation: str) -> None:
    """Reject changing the source of a terminal occurrence pattern."""
    from cbpf.frontend.components.component import OccurrencePattern

    if any(
        isinstance(root, OccurrencePattern) and root.to_ir().source is source
        for root in active_owner_roots(required=False)
    ):
        raise ForgeError(
            "INVALID_OCCURRENCE_PATTERN",
            f"{operation} the source before its terminal pattern.",
            "model_definition",
        )
