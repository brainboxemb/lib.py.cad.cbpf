"""User-facing geometry operations over one immutable intent."""

from __future__ import annotations

from forge.ir.shape import BooleanIR, ShapeIR

__all__ = ["Shape"]


class Shape:
    """A geometry object with shared placement and composition operations."""

    def __init__(self, intent: ShapeIR) -> None:
        """Own one immutable backend-neutral shape definition."""
        self._intent = intent

    def __add__(self, other: Shape) -> Shape:
        """Create a composite Shape by Boolean union."""
        if not isinstance(other, Shape):
            return NotImplemented
        return Shape(ShapeIR(BooleanIR(self.to_ir(), other.to_ir())))

    def __or__(self, other: Shape) -> Shape:
        """Alias for Boolean union (+)."""
        return self + other

    def __sub__(self, other: Shape) -> Shape:
        """Subtract the right shape from the left shape."""
        if not isinstance(other, Shape):
            return NotImplemented
        return Shape(ShapeIR(BooleanIR(self.to_ir(), other.to_ir(), "cut")))

    def __and__(self, other: Shape) -> Shape:
        """Keep the geometry shared by both shapes."""
        if not isinstance(other, Shape):
            return NotImplemented
        return Shape(ShapeIR(BooleanIR(self.to_ir(), other.to_ir(), "intersect")))

    def move(self, x: float = 0, y: float = 0, z: float = 0) -> Shape:
        """Return a new Shape at a relative XYZ displacement in mm.

        Args:
            x: Relative displacement along X.
            y: Relative displacement along Y.
            z: Relative displacement along Z.

        Returns:
            A translated shape without modifying the original.
        """
        return Shape(self._intent.translated(x, y, z))

    def to_ir(self) -> ShapeIR:
        """Return the immutable intent; no second tree is built."""
        return self._intent
