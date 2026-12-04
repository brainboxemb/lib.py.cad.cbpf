"""Backend-neutral named scalar declarations."""

import math
from dataclasses import dataclass

from forge.ir.scalar import LiteralIR, ScalarIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ParameterIR(ScalarIR):
    """A named declaration with an optional authored unit intent.

    None means infer the unit at the geometry use site; an empty string
    means explicitly unitless. Dependencies remain typed expression nodes.
    """

    name: str
    expression: ScalarIR
    unit: str | None = None

    def __post_init__(self) -> None:
        """Reject invalid public names and unsupported unit declarations."""
        if not self.name.isidentifier() or self.name.startswith("_"):
            raise ForgeError("INVALID_PARAMETER_NAME", self.name, "model_definition")
        if self.unit not in (None, "", "mm", "cm", "m", "in", "ft", "deg", "rad"):
            raise ForgeError(
                "INVALID_PARAMETER_UNIT", str(self.unit), "model_definition"
            )

    def evaluate(self) -> float:
        """Evaluate in canonical millimeters, degrees or unitless values."""
        value = self.expression.evaluate()
        if isinstance(self.expression, LiteralIR):
            value *= _UNIT_SCALE[self.unit or ""]
        return value

    def to_dict(self) -> dict[str, object]:
        """Return a structured declaration and its expression."""
        return {
            "type": "parameter",
            "name": self.name,
            "unit": self.unit,
            "expression": self.expression.to_dict(),
        }


@dataclass(frozen=True)
class DimensionedLiteralIR(ScalarIR):
    """A fixed numeric value with explicit display-unit intent."""

    value: float
    unit: str

    def __post_init__(self) -> None:
        """Validate a literal without introducing a parameter identity."""
        literal = LiteralIR(self.value)
        if self.unit not in _UNIT_SCALE:
            raise ForgeError(
                "INVALID_PARAMETER_UNIT", str(self.unit), "model_definition"
            )
        object.__setattr__(self, "value", literal.value)

    def evaluate(self) -> float:
        """Return the fixed value in canonical units."""
        return self.value * _UNIT_SCALE[self.unit]

    def to_dict(self) -> dict[str, object]:
        """Retain the original value and unit, never a named declaration."""
        return {"type": "dimensioned_literal", "value": self.value, "unit": self.unit}


_UNIT_SCALE = {
    "": 1.0,
    "mm": 1.0,
    "cm": 10.0,
    "m": 1000.0,
    "in": 25.4,
    "ft": 304.8,
    "deg": 1.0,
    "rad": 180.0 / math.pi,
}


def unit_role(unit: str) -> str:
    """Map a supported display unit to its canonical dimensional role."""
    if unit in ("mm", "cm", "m", "in", "ft"):
        return "mm"
    if unit in ("deg", "rad"):
        return "deg"
    return unit


def unit_from_name(name: str) -> str | None:
    """Recognize the existing unit suffix vocabulary without case sensitivity."""
    suffix = name.rsplit("_", 1)[-1].lower() if "_" in name else None
    if suffix in ("count", "ratio"):
        return ""
    return suffix if suffix in _UNIT_SCALE else None
