"""Backend-neutral scalar expressions and numeric inspection."""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Literal

from forge.shared.diagnostics import ForgeError


class ScalarIR(ABC):
    """A scalar expression independent of Python authoring and CAD runtimes."""

    @abstractmethod
    def evaluate(self) -> float:
        """Return the numeric value without changing the expression."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return structured inspection data."""


@dataclass(frozen=True)
class LiteralIR(ScalarIR):
    """A finite, dimensionless numeric literal."""

    value: float

    def __post_init__(self) -> None:
        """Reject booleans and non-finite numeric values."""
        if (
            isinstance(self.value, bool)
            or not isinstance(self.value, (int, float))
            or not math.isfinite(self.value)
        ):
            raise ForgeError(
                "INVALID_SCALAR", "Expected a finite number.", "model_definition"
            )
        object.__setattr__(self, "value", float(self.value))

    def evaluate(self) -> float:
        """Return the authored literal."""
        return self.value

    def to_dict(self) -> dict[str, object]:
        """Return the typed literal."""
        return {"type": "literal", "value": self.value}


@dataclass(frozen=True)
class NegateIR(ScalarIR):
    """Arithmetic negation of a scalar."""

    operand: ScalarIR

    def evaluate(self) -> float:
        """Evaluate negation."""
        return -self.operand.evaluate()

    def to_dict(self) -> dict[str, object]:
        """Retain the operand rather than its current value."""
        return {"type": "negate", "operand": self.operand.to_dict()}


@dataclass(frozen=True)
class BinaryIR(ScalarIR):
    """One supported arithmetic operation with two ordered operands."""

    operator: Literal["+", "-", "*", "/"]
    left: ScalarIR
    right: ScalarIR

    def evaluate(self) -> float:
        """Evaluate for inspection or validation, preserving the original IR."""
        left = self.left.evaluate()
        right = self.right.evaluate()
        match self.operator:
            case "+":
                result = left + right
            case "-":
                result = left - right
            case "*":
                result = left * right
            case "/":
                if right == 0:
                    raise ForgeError(
                        "SCALAR_DIVISION_BY_ZERO",
                        "Division by zero.",
                        "model_definition",
                    )
                result = left / right
        if not math.isfinite(result):
            raise ForgeError(
                "INVALID_SCALAR", "Non-finite expression result.", "model_definition"
            )
        return result

    def to_dict(self) -> dict[str, object]:
        """Return an ordered expression tree."""
        return {
            "type": "binary",
            "operator": self.operator,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


def scalar_value(value: float | ScalarIR) -> float:
    """Read an initial value for validation, without discarding authored intent."""
    return value.evaluate() if isinstance(value, ScalarIR) else value


def add_scalar(a: float | ScalarIR, b: float | ScalarIR) -> float | ScalarIR:
    """Compose two coordinates, preserving every nontrivial dependency."""
    if not isinstance(a, ScalarIR) and not isinstance(b, ScalarIR):
        return a + b
    if not isinstance(a, ScalarIR) and a == 0:
        return b
    if not isinstance(b, ScalarIR) and b == 0:
        return a
    return BinaryIR(
        "+",
        a if isinstance(a, ScalarIR) else LiteralIR(a),
        b if isinstance(b, ScalarIR) else LiteralIR(b),
    )
