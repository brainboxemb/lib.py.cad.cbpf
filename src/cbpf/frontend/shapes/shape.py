"""Common frontend interface to an authored geometry definition."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cbpf.ir.geometry import ShapeIR


class Shape(ABC):
    """A 2D or 3D geometry object, independent of CAD execution."""

    @abstractmethod
    def to_ir(self) -> ShapeIR:
        """Return the existing authored geometry definition."""
        ...
