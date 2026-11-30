"""Frontend geometry and Boolean intent."""

from __future__ import annotations

from abc import ABC, abstractmethod

from forge.ir.boolean import BooleanIR
from forge.ir.shape import ShapeIR

__all__ = ["Shape", "BooleanShape"]


class Shape(ABC):
    """A geometry object that can express its backend-neutral intent."""

    def __add__(self, other: Shape) -> BooleanShape:
        """Create Boolean Join intent; no backend is executed."""
        if not isinstance(other, Shape):
            return NotImplemented
        return BooleanShape(self, other)

    def __or__(self, other: Shape) -> BooleanShape:
        """Alias for Boolean Join (+)."""
        return self + other

    @abstractmethod
    def to_ir(self) -> ShapeIR:
        """Return the geometry definition."""


class BooleanShape(Shape):
    """A Boolean Join of two geometry operands in declaration order."""

    def __init__(self, left: Shape, right: Shape) -> None:
        """Store the two operands without evaluating geometry."""
        if not isinstance(left, Shape) or not isinstance(right, Shape):
            raise TypeError("Boolean Join requires two Shape operands.")
        self._left = left
        self._right = right

    def to_ir(self) -> BooleanIR:
        """Preserve the operand tree in backend-neutral IR."""
        return BooleanIR(self._left.to_ir(), self._right.to_ir())
