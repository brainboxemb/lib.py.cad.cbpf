"""Public CAD primitives."""

from forge.ir import BoxIR


class Box:
    """A rectangular solid intent, centered in XY with its base at Z=0.

    Dimensions are in millimeters. Construction does not execute geometry.
    """

    def __init__(self, length: float, width: float, height: float) -> None:
        """Create a box intent.

        Args:
            length: Positive dimension along X.
            width: Positive dimension along Y.
            height: Positive dimension along Z.

        Raises:
            TypeError: A dimension is not an int or float, or is a bool.
            ValueError: A dimension is not finite and strictly positive.
        """
        self._ir = BoxIR(length, width, height)

    def to_ir(self) -> BoxIR:
        """Return the immutable backend-independent box definition."""
        return self._ir
