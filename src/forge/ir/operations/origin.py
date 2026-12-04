"""Authored origin semantics shared by body operations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from forge.ir.shape import ScalarXYZ, ShapeIR


class AuthoredOriginIR(ABC):
    """An operation that determines its authored origin from its operands."""

    @abstractmethod
    def origin_coordinates(self) -> ScalarXYZ:
        """Return the authored origin without resolving native topology."""


class SourceOperationIR(AuthoredOriginIR):
    """An operation whose authored origin follows its source by default."""

    source: ShapeIR

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the source's symbolic authored origin."""
        return self.source.origin_coordinates()
