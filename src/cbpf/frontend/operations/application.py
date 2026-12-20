"""Internal contract for applying authored operands to a material receiver."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal, Protocol, runtime_checkable

from cbpf.frontend.authoring import require_application
from cbpf.ir.operations.history import Continuity, Relation, lineage_of
from cbpf.ir.shape import BooleanIR, JointCutIR, Shape3DIR
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from cbpf.frontend.shapes.shape3d import Shape3D


@runtime_checkable
class Operand(Protocol):
    """Apply neutral intent without creating roots or touching the backend."""

    def _accepts_relation(self, relation: Relation) -> bool: ...
    def _apply_to(self, receiver: Shape3DIR, relation: Relation) -> Application: ...
    def _source_key(self) -> object: ...


@dataclass(frozen=True)
class Application:
    """Prepared ordered receiver snapshots and consumed independent roots."""

    steps: tuple[Shape3DIR, ...]
    consumed: tuple[object, ...] = ()


def prepare_boolean(
    operand: Shape3D, receiver: Shape3DIR, relation: Relation
) -> Application:
    """Prepare a solid Boolean without registering or consuming roots."""
    operand._require_scalar_result()
    require_application(operand)
    operation: Literal["join", "cut", "intersect"]
    if relation is Relation.JOIN:
        operation = "join"
    elif relation is Relation.CUT:
        operation = "cut"
    else:
        assert relation is Relation.INTERSECT
        operation = "intersect"
    intent = Shape3DIR(
        BooleanIR(receiver, operand.to_ir(), operation), name=receiver.name
    )
    return Application((intent,), (operand,))


def apply_operand(receiver: Shape3D, other: object, relation: Relation) -> Shape3D:
    """Check the prepared receiver chain and commit all steps atomically."""
    from cbpf.frontend.shapes.shape3d import Shape3D, _commit_application

    if not isinstance(other, Operand) or not other._accepts_relation(relation):
        return NotImplemented
    receiver._require_scalar_result()
    require_application(receiver)
    application = other._apply_to(receiver.to_ir(), relation)
    if (
        not isinstance(application, Application)
        or not isinstance(application.steps, tuple)
        or not application.steps
        or not all(isinstance(step, Shape3DIR) for step in application.steps)
        or not isinstance(application.consumed, tuple)
        or not all(isinstance(root, Shape3D) for root in application.consumed)
    ):
        raise ForgeError(
            "INVALID_FEATURE", "Invalid prepared application.", "model_definition"
        )
    require_application(*application.consumed)
    previous = receiver.to_ir()
    for intent in application.steps:
        lineage = lineage_of(intent)
        if (
            lineage is None
            or lineage.receiver is not previous
            or lineage.continuity is not Continuity.SAME
        ):
            raise ForgeError(
                "INVALID_FEATURE",
                "Invalid applied receiver chain.",
                "model_definition",
            )
        previous = intent
    return _commit_application(application.steps, receiver, *application.consumed)


def joint_cut(*, targets: tuple[Shape3D, ...], tool: Shape3D) -> Shape3D:
    """Prepare an exclusive joint cut and use the existing material commit."""
    from cbpf.frontend.shapes.shape3d import (
        Shape3D,
        _commit_exclusive,
        _require_exclusive_roots,
    )

    if (
        not isinstance(targets, tuple)
        or len(targets) < 2
        or not all(isinstance(target, Shape3D) for target in targets)
        or not isinstance(tool, Shape3D)
        or len({id(target) for target in targets}) != len(targets)
        or any(target is tool for target in targets)
    ):
        raise ForgeError(
            "INVALID_BOOLEAN",
            "Joint cut requires distinct authored targets and a separate tool.",
            "model_definition",
        )
    operands = (*targets, tool)
    for operand in operands:
        operand._require_scalar_result()
    remaining = _require_exclusive_roots(
        *operands, operation="Joint cut", code="INVALID_BOOLEAN"
    )
    intent = Shape3DIR(
        JointCutIR(tuple(target.to_ir() for target in targets), tool.to_ir())
    )
    return _commit_exclusive(intent, remaining, *operands)
