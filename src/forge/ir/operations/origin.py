"""Authored origin semantics shared by body operations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from forge.ir.operations.history import Lineage

if TYPE_CHECKING:
    from forge.ir.shape import ScalarXYZ, ShapeIR


class AuthoredOriginIR(ABC):
    """An operation that determines its authored origin from its operands."""

    def lineage(self) -> Lineage | None:
        """Return no receiver unless the operation defines one."""
        return None

    @abstractmethod
    def origin_coordinates(self) -> ScalarXYZ:
        """Return the authored origin without resolving native topology."""


class SourceOperationIR(AuthoredOriginIR):
    """An operation whose authored origin follows its source by default."""

    source: ShapeIR

    def lineage(self) -> Lineage:
        """Return the default same-receiver modifier relationship."""
        return Lineage(self.source)

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the source's symbolic authored origin."""
        return self.source.origin_coordinates()
