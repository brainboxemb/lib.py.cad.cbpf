"""Frontend contract for model geometry."""

from abc import ABC, abstractmethod

from forge.ir.shape import ShapeIR


class Shape(ABC):
    """A geometry object that can express its backend-neutral intent."""

    @abstractmethod
    def to_ir(self) -> ShapeIR:
        """Return the geometry definition."""
