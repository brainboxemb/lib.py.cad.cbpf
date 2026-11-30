"""User-facing geometry operations over one immutable intent."""

from __future__ import annotations

from forge.geometry import Anchor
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

        Primitive moves set initial placement; composite moves preserve
        an ordered body operation in history.

        Args:
            x: Relative displacement along X.
            y: Relative displacement along Y.
            z: Relative displacement along Z.

        Returns:
            A translated shape without modifying the original.
        """
        return Shape(self._intent.translated(x, y, z))

    def at(
        self,
        x: float = 0,
        y: float = 0,
        z: float = 0,
        *,
        anchor: Anchor | str | None = None,
    ) -> Shape:
        """Return a shape positioned at absolute XYZ coordinates in mm.

        Args:
            x: Absolute X coordinate.
            y: Absolute Y coordinate.
            z: Absolute Z coordinate.
            anchor: Primitive bounds datum; None uses the inherited local origin.

        Returns:
            A new positioned shape, preserving its original local datum.

        Raises:
            ForgeError: Invalid coordinates or an explicit composite anchor.
        """
        return Shape(self._intent.positioned(x, y, z, anchor))

    def to_ir(self) -> ShapeIR:
        """Return the immutable intent; no second tree is built."""
        return self._intent
