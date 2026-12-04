"""Backend-neutral Boolean operation intent."""

from dataclasses import dataclass
from typing import Literal

from forge.diagnostics import ForgeError
from forge.ir.shape import ShapeIR


@dataclass(frozen=True)
class BooleanIR(ShapeIR):
    """Ordered binary Boolean intent (Join in this snapshot).

    Attributes:
        left: First operand.
        right: Second operand.
        operation: Boolean operation, limited to join in S4.
    """

    left: ShapeIR
    right: ShapeIR
    operation: Literal["join"] = "join"

    def __post_init__(self) -> None:
        """Reject invalid direct IR input."""
        if (
            not isinstance(self.left, ShapeIR)
            or not isinstance(self.right, ShapeIR)
            or self.operation != "join"
        ):
            raise ForgeError(
                "INVALID_BOOLEAN",
                "Step0004 requires two ShapeIR operands and the join operation.",
                "model_definition",
            )

    def to_dict(self) -> dict[str, object]:
        """Return the ordered nested operation for inspection."""
        return {
            "type": "boolean",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }
