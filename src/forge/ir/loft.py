"""Neutral ordered two-section loft intent."""

from dataclasses import dataclass

from forge.ir.scalar import scalar_value
from forge.ir.sketch import SketchIR, Text2DIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.plane import Plane


@dataclass(frozen=True)
class LoftIR:
    """Two distinct standalone closed sections in their authored order."""

    sections: tuple[SketchIR, SketchIR]

    def __post_init__(self) -> None:
        """Require one region per section and distinct parallel planes."""
        if (
            not isinstance(self.sections, tuple)
            or len(self.sections) != 2
            or not all(isinstance(s, SketchIR) for s in self.sections)
        ):
            raise _invalid("Expected exactly two completed sketch sections.")
        first, second = self.sections
        if (
            not isinstance(first.plane, Plane)
            or first.plane is not second.plane
            or first is second
            or scalar_value(first.offset) == scalar_value(second.offset)
            or any(
                s.origin is not None
                or s.rotation is not None
                or len(s.entities) != 1
                or s.patterns
                or isinstance(s.entities[0], Text2DIR)
                for s in self.sections
            )
        ):
            raise _invalid("Expected single profiles on distinct parallel planes.")

    def to_dict(self) -> dict[str, object]:
        """Retain the ordered associative sections."""
        return {
            "type": "loft",
            "sections": [s.to_dict() for s in self.sections],
        }


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_LOFT", message, "model_definition")
