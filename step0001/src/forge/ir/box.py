"""Backend-independent model intent."""

import math
from dataclasses import dataclass

from forge.diagnostics import invalid_dimension
from forge.ir.shape import ShapeIR


@dataclass(frozen=True)
class BoxIR(ShapeIR):
    """Immutable box centered on the XYZ origin, in millimeters.

    Attributes:
        length: Positive X dimension.
        width: Positive Y dimension.
        height: Positive Z dimension.
    """

    length: float
    width: float
    height: float

    def __post_init__(self) -> None:
        """Validate and normalize every dimension, including direct IR input."""
        for name in ("length", "width", "height"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise invalid_dimension(name, "an int or float (not bool)")
            try:
                dimension = float(value)
            except OverflowError as error:
                raise invalid_dimension(name, "finite") from error
            if not math.isfinite(dimension) or dimension <= 0:
                raise invalid_dimension(name, "finite and positive")
            object.__setattr__(self, name, dimension)

    def to_dict(self) -> dict[str, object]:
        """Return the box inspection representation."""
        return {
            "type": "box",
            "length": self.length,
            "width": self.width,
            "height": self.height,
        }
