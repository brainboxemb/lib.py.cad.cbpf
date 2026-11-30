"""Backend-independent model intent."""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class BoxIR:
    """Immutable box definition in millimeters.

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
                raise TypeError(f"{name} must be an int or float")
            try:
                dimension = float(value)
            except OverflowError as error:
                raise ValueError(f"{name} must be finite") from error
            if not math.isfinite(dimension) or dimension <= 0:
                raise ValueError(f"{name} must be finite and positive")
            object.__setattr__(self, name, dimension)


__all__ = ["BoxIR"]
