"""Backend-neutral extrusion and independently authored extent."""

import math
from dataclasses import dataclass

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.direction import Direction
from forge.ir.sketch import ProfileIR, SketchIR


@dataclass(frozen=True)
class ExtrudeIR:
    """One solid extrusion from an immutable sketch or planar expression."""

    source: SketchIR | ProfileIR
    distance: float | tuple[float, float]
    direction: Direction | None = None

    def __post_init__(self) -> None:
        """Validate source and preserve scalar, symmetric or interval intent."""
        if not isinstance(self.source, (SketchIR, ProfileIR)):
            raise ForgeError(
                "INVALID_EXTRUDE", "Expected planar source.", "model_definition"
            )
        if self.direction is not None and not isinstance(self.direction, Direction):
            raise _invalid()
        if isinstance(self.distance, tuple):
            if (
                len(self.distance) != 2
                or self.direction is not None
                or not all(_finite(value) for value in self.distance)
            ):
                raise _invalid()
            lower, upper = self.distance
            if not lower <= 0 <= upper or lower >= upper:
                raise _invalid()
        elif (
            not _finite(self.distance)
            or self.distance == 0
            or (self.direction is not None and self.distance < 0)
        ):
            raise _invalid()

    def bounds(self) -> tuple[float, float]:
        """Resolve signed extent along the sketch normal."""
        if isinstance(self.distance, tuple):
            return self.distance
        if self.direction is Direction.BOTH:
            return (-self.distance / 2, self.distance / 2)
        if self.direction is Direction.NEGATIVE or self.distance < 0:
            return (-abs(self.distance), 0)
        return (0, self.distance)

    def to_dict(self) -> dict[str, object]:
        """Retain authored distance convention and source dependency."""
        return {
            "type": "extrude",
            "source": self.source.to_dict(),
            "distance": (
                list(self.distance)
                if isinstance(self.distance, tuple)
                else self.distance
            ),
            "direction": self.direction.value if self.direction is not None else None,
        }


def _finite(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _invalid() -> ForgeError:
    return ForgeError(
        "INVALID_EXTRUDE",
        "Expected nonzero finite distance or ordered bounds spanning zero.",
        "model_definition",
    )
