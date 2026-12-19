"""Internal contract for applying authored operands to a material receiver."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from cbpf.ir.operations.history import Relation

if TYPE_CHECKING:
    from cbpf.ir.shape import Shape3DIR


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
