"""Backend-neutral relative translation intent."""

import math
from dataclasses import dataclass

from forge.diagnostics import ForgeError
from forge.ir.shape import ShapeIR


@dataclass(frozen=True)
class TranslationIR(ShapeIR):
    """Translate a geometry operand by finite relative offsets in millimeters.

    Attributes:
        shape: Geometry being translated.
        x: Relative X displacement.
        y: Relative Y displacement.
        z: Relative Z displacement.
    """

    shape: ShapeIR
    x: float
    y: float
    z: float

    def __post_init__(self) -> None:
        """Validate direct IR input and normalize coordinates."""
        if not isinstance(self.shape, ShapeIR):
            raise ForgeError(
                "INVALID_TRANSLATION",
                "Translation requires a ShapeIR operand.",
                "model_definition",
            )
        for name in ("x", "y", "z"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise self._invalid_offset(name)
            try:
                offset = float(value)
            except OverflowError as error:
                raise self._invalid_offset(name) from error
            if not math.isfinite(offset):
                raise self._invalid_offset(name)
            object.__setattr__(self, name, offset)

    def to_dict(self) -> dict[str, object]:
        """Return the translation and its nested operand for inspection."""
        return {
            "type": "translation",
            "x": self.x,
            "y": self.y,
            "z": self.z,
            "shape": self.shape.to_dict(),
        }

    @staticmethod
    def _invalid_offset(name: str) -> ForgeError:
        return ForgeError(
            "INVALID_TRANSLATION",
            f"Translation offset {name} must be a finite int or float (not bool).",
            "model_definition",
            details={"coordinate": name},
        )
