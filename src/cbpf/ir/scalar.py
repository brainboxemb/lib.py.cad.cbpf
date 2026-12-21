"""Backend-neutral scalar expressions and numeric inspection."""

from __future__ import annotations

import builtins
import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Literal

from cbpf.shared.diagnostics import ForgeError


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
    """A finite numeric literal whose role is resolved at its use site."""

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
    operand_roles: tuple[str, str] | None = None

    def __post_init__(self) -> None:
        """Validate the explicit role of a derived length-by-factor product."""
        if self.operand_roles is not None and (
            self.operator != "*" or self.operand_roles != ("mm", "")
        ):
            raise ForgeError(
                "INVALID_SCALAR", "Invalid derived operand roles.", "model_definition"
            )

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
        result: dict[str, object] = {
            "type": "binary",
            "operator": self.operator,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }
        if self.operand_roles is not None:
            result["operand_roles"] = list(self.operand_roles)
        return result


@dataclass(frozen=True)
class FunctionIR(ScalarIR):
    """One named mathematical operation over neutral scalar operands."""

    name: Literal["min", "max", "sqrt", "abs", "round", "floor", "atan", "sin", "cos"]
    arguments: tuple[ScalarIR, ...]

    def __post_init__(self) -> None:
        """Reject invalid operations and arity before lowering."""
        if self.name in ("min", "max"):
            valid = len(self.arguments) >= 2
        else:
            valid = (
                self.name in ("sqrt", "abs", "round", "floor", "atan", "sin", "cos")
                and len(self.arguments) == 1
            )
        if not valid or not all(isinstance(arg, ScalarIR) for arg in self.arguments):
            raise ForgeError("INVALID_SCALAR_FUNCTION", self.name, "model_definition")

    def evaluate(self) -> float:
        """Evaluate using canonical numbers, with atan returning degrees."""
        values = tuple(arg.evaluate() for arg in self.arguments)
        try:
            match self.name:
                case "min":
                    result = builtins.min(values)
                case "max":
                    result = builtins.max(values)
                case "sqrt":
                    result = math.sqrt(values[0])
                case "abs":
                    result = builtins.abs(values[0])
                case "round":
                    fraction, whole = math.modf(values[0])
                    result = (
                        whole + math.copysign(1, fraction)
                        if builtins.abs(fraction) >= 0.5
                        else whole
                    )
                case "floor":
                    result = float(math.floor(values[0]))
                case "atan":
                    result = math.degrees(math.atan(values[0]))
                case "sin":
                    result = math.sin(math.radians(values[0]))
                case "cos":
                    result = math.cos(math.radians(values[0]))
        except (ValueError, OverflowError) as error:
            raise ForgeError(
                "INVALID_SCALAR_FUNCTION", str(error), "model_definition"
            ) from error
        if not math.isfinite(result):
            raise ForgeError(
                "INVALID_SCALAR_FUNCTION", "Non-finite result.", "model_definition"
            )
        return result

    def to_dict(self) -> dict[str, object]:
        """Retain the operation and dependencies instead of a numeric result."""
        return {
            "type": "function",
            "name": self.name,
            "arguments": [arg.to_dict() for arg in self.arguments],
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


def scale_scalar(value: float | ScalarIR, factor: float) -> float | ScalarIR:
    """Scale a length by a literal factor without freezing its dependencies."""
    if factor == 0:
        return 0
    if not isinstance(value, ScalarIR):
        return value * factor
    if factor == 1:
        return value
    if factor == -1:
        return NegateIR(value)
    return BinaryIR("*", value, LiteralIR(factor))


def scale_length_by(
    value: float | ScalarIR, factor: float | ScalarIR
) -> float | ScalarIR:
    """Compose a length and unitless factor without inferring derived roles."""
    if not isinstance(factor, ScalarIR):
        return scale_scalar(value, factor)
    if not isinstance(value, ScalarIR) and value == 0:
        return 0
    return BinaryIR(
        "*",
        value if isinstance(value, ScalarIR) else LiteralIR(value),
        factor,
        operand_roles=("mm", ""),
    )


def maximum_scalar(a: float | ScalarIR, b: float | ScalarIR) -> float | ScalarIR:
    """Preserve the editable maximum of two authored scalar values."""
    if isinstance(a, ScalarIR) or isinstance(b, ScalarIR):
        return FunctionIR(
            "max",
            (
                a if isinstance(a, ScalarIR) else LiteralIR(a),
                b if isinstance(b, ScalarIR) else LiteralIR(b),
            ),
        )
    return builtins.max(a, b)
