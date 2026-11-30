"""Frontend geometry and Boolean intent."""

from __future__ import annotations

from abc import ABC, abstractmethod

from forge.ir.boolean import BooleanIR
from forge.ir.shape import ShapeIR
from forge.ir.translation import TranslationIR

__all__ = ["Shape", "BooleanShape", "TranslationShape"]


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

    def move(self, x: float = 0, y: float = 0, z: float = 0) -> TranslationShape:
        """Translate this geometry intent by relative XYZ offsets in mm.

        Args:
            x: Relative displacement along X.
            y: Relative displacement along Y.
            z: Relative displacement along Z.

        Returns:
            A translated shape without modifying the original.

        Raises:
            ForgeError: An offset is not a finite number.
        """
        return TranslationShape(self, x, y, z)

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


class TranslationShape(Shape):
    """A relative translation of a shape or composite geometry intent."""

    def __init__(self, shape: Shape, x: float, y: float, z: float) -> None:
        """Store validated translation intent without evaluating geometry."""
        self._ir = TranslationIR(shape.to_ir(), x, y, z)

    def to_ir(self) -> TranslationIR:
        """Return the immutable translation and its operand."""
        return self._ir
