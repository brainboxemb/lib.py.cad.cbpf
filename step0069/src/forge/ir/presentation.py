"""Immutable neutral physical material and display color values."""

import math
import re
from dataclasses import dataclass

from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class MaterialIR:
    """A design-owned physical material with optional opaque default look."""

    name: str
    density_g_cm3: float
    color: str | None = None

    def __post_init__(self) -> None:
        """Normalize and validate a material definition."""
        if not isinstance(self.name, str) or not 1 <= len(self.name.strip()) <= 128:
            raise _invalid("Expected a material name of 1–128 characters.")
        value = self.density_g_cm3
        if (
            type(value) not in (int, float)
            or not math.isfinite(value)
            or not 0 < value <= 1000
        ):
            raise _invalid("Density must be greater than 0 and at most 1000 g/cm³.")
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "density_g_cm3", float(value))
        if self.color is not None:
            object.__setattr__(self, "color", rgb_color(self.color))

    def to_dict(self) -> dict[str, object]:
        """Return inspectable physical definition without native identities."""
        return {
            "name": self.name,
            "density_g_cm3": self.density_g_cm3,
            "color": self.color,
        }


def rgb_color(color: str) -> str:
    """Validate an opaque hex RGB color and normalize to uppercase."""
    if not isinstance(color, str) or re.fullmatch(r"#[0-9A-Fa-f]{6}", color) is None:
        raise ForgeError(
            "INVALID_APPEARANCE", "Expected #RRGGBB.", "model_definition"
        )
    return color.upper()


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_MATERIAL", message, "model_definition")
