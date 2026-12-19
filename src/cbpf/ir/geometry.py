"""Common geometry definitions and access to their original operations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from cbpf.ir.operations.history import (
    OperationCollection,
    OperationIR,
    OrderedOperationCollection,
)


if TYPE_CHECKING:
    from cbpf.ir.primitives2d.profile import Entity2DIR


class ShapeIR(ABC):
    """Common contract for authored geometry in any dimension."""

    @property
    @abstractmethod
    def operations(self) -> OperationCollection[OperationIR]:
        """Return the original operations on this shape in authored order."""
        ...

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Serialize the authored geometry definition."""
        ...


class Shape2DIR(ShapeIR):
    """A planar geometry definition, not necessarily a material profile."""

    @property
    def operations(self) -> OperationCollection[OperationIR]:
        """Read the operation history without copying independent tools."""
        operations: list[OperationIR] = []
        current: Shape2DIR | None = self
        while current is not None:
            if isinstance(current, OperationIR):
                operations.append(current)
            current = current._history_source()
        return OrderedOperationCollection(tuple(reversed(operations)))

    def entity_geometry(self) -> Entity2DIR | None:
        """Return calculated closed entity geometry, if represented by one entity."""
        return None

    @abstractmethod
    def is_profile_expression(self) -> bool:
        """Identify a material expression without evaluating CAD geometry."""
        ...

    def _history_source(self) -> Shape2DIR | None:
        """Return the previous expression of this shape, if any."""
        return None
