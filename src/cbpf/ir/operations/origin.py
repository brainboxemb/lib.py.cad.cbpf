"""Authored origin semantics shared by body operations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from cbpf.ir.operations.history import Lineage, OperationIR, SourceContinuity

if TYPE_CHECKING:
    from cbpf.ir.shape import ScalarXYZ, ShapeIR


class AuthoredOriginIR(OperationIR, ABC):
    """An operation that determines its authored origin from its operands."""

    @abstractmethod
    def origin_coordinates(self) -> ScalarXYZ:
        """Return the authored origin without resolving native topology."""


class SourceOperationIR(AuthoredOriginIR):
    """An operation whose authored origin follows its source by default."""

    source: ShapeIR
    _source_continuity = SourceContinuity.STOP

    def lineage(self) -> Lineage:
        """Return the default same-receiver modifier relationship."""
        return Lineage(self.source, source_continuity=self._source_continuity)

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the source's symbolic authored origin."""
        return self.source.origin_coordinates()
