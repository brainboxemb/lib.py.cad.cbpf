"""Authored planar Boolean and translation operations."""

from dataclasses import dataclass

from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.operations.history import OperandCollection, OperandReference, OperationIR
from cbpf.ir.primitives2d.profile import ProfileIR, validate_position
from cbpf.ir.scalar import ScalarIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class Boolean2DIR(ProfileIR, OperationIR):
    """Planar set operation, distinct from a collection of sketch contours."""

    operation: str
    left: ProfileIR
    right: ProfileIR

    def __post_init__(self) -> None:
        """Reject invalid operations and non-planar operands."""
        if self.operation not in {"join", "cut", "intersect"} or not all(
            isinstance(operand, ProfileIR) for operand in (self.left, self.right)
        ):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected two planar profiles.", "model_definition"
            )

    def operands(self) -> OperandCollection:
        """Retain the exact planar Boolean operands and their roles."""
        return OperandCollection(
            (
                OperandReference("receiver", self.left),
                OperandReference("tool", self.right),
            )
        )

    def to_dict(self) -> dict[str, object]:
        """Preserve both operands and the authored operation."""
        return {
            "type": "boolean2d",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


@dataclass(frozen=True)
class ProfileMoveIR(ProfileIR, OperationIR):
    """Translate a planar expression without changing either operand."""

    source: ProfileIR
    offset: tuple[float | ScalarIR, float | ScalarIR]

    def __post_init__(self) -> None:
        """Validate local displacement."""
        validate_position(self.offset)

    def operands(self) -> OperandCollection:
        """Retain the original planar expression without a second history."""
        return OperandCollection((OperandReference("source", self.source),))

    def to_dict(self) -> dict[str, object]:
        """Serialize the independent placement."""
        return {
            "type": "profile_move",
            "source": self.source.to_dict(),
            "offset": [dimension_dict(value) for value in self.offset],
        }
