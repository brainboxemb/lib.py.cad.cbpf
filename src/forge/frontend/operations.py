"""Internal contract for applying authored operands to a material receiver."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from forge.ir.operations.history import Relation

if TYPE_CHECKING:
    from forge.ir.shape import ShapeIR


@runtime_checkable
class Operand(Protocol):
    """Apply neutral intent without creating roots or touching the backend."""

    def _accepts_relation(self, relation: Relation) -> bool: ...
    def _apply_to(self, receiver: ShapeIR, relation: Relation) -> Application: ...
    def _source_key(self) -> object: ...


@dataclass(frozen=True)
class Application:
    """Prepared ordered receiver snapshots and consumed independent roots."""

    steps: tuple[ShapeIR, ...]
    consumed: tuple[object, ...] = ()
