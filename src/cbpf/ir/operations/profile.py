"""Authored planar operations and their coordinate calculations."""

from dataclasses import dataclass, replace

from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.operations.history import (
    MoveIR,
    OperandCollection,
    OperandReference,
    OperationIR,
)
from cbpf.ir.primitives2d.contour import ArcThroughSegmentIR, ContourIR
from cbpf.ir.primitives2d.profile import Entity2DIR, validate_position
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class Boolean2DIR(Shape2DIR, OperationIR):
    """Planar set operation, distinct from a collection of sketch contours."""

    operation: str
    left: Shape2DIR
    right: Shape2DIR

    def __post_init__(self) -> None:
        """Reject invalid operations and non-planar operands."""
        if self.operation not in {"join", "cut", "intersect"} or not all(
            isinstance(operand, Shape2DIR) and operand.is_profile_expression()
            for operand in (self.left, self.right)
        ):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected two planar profiles.", "model_definition"
            )

    def is_profile_expression(self) -> bool:
        """Both operands must describe material regions."""
        return self.left.is_profile_expression() and self.right.is_profile_expression()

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

    def _history_source(self) -> Shape2DIR:
        """Continue the receiver history, not the independent tool history."""
        return self.left


@dataclass(frozen=True)
class Move2DIR(Shape2DIR, MoveIR[Shape2DIR, tuple[float | ScalarIR, float | ScalarIR]]):
    """Translate a planar expression without changing either operand."""

    source: Shape2DIR
    offset: tuple[float | ScalarIR, float | ScalarIR]

    def __post_init__(self) -> None:
        """Validate local displacement."""
        if not isinstance(self.source, Shape2DIR):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected planar geometry.", "model_definition"
            )
        validate_position(self.offset)

    def entity_geometry(self) -> Entity2DIR | None:
        """Calculate the translated entity without modifying the source or move."""
        entity = self.source.entity_geometry()
        if entity is None:
            return None
        return entity.translated(*self.offset)

    def is_profile_expression(self) -> bool:
        """A move preserves the source's planar material classification."""
        return self.source.is_profile_expression()

    def operands(self) -> OperandCollection:
        """Retain the original planar expression without a second history."""
        return OperandCollection((OperandReference("source", self.source),))

    def to_dict(self) -> dict[str, object]:
        """Serialize the independent placement."""
        return {
            "type": "move2d",
            "source": self.source.to_dict(),
            "offset": self.offset_dict(),
        }

    def _history_source(self) -> Shape2DIR:
        """Continue the history of the translated shape."""
        return self.source


def reflect_contour(entity: Shape2DIR, sx: int, sy: int) -> Shape2DIR:
    """Clone a contour and reflect coordinates without evaluating expressions."""

    def point(
        value: tuple[float | ScalarIR, float | ScalarIR],
    ) -> tuple[float | ScalarIR, float | ScalarIR]:
        return scale_scalar(value[0], sx), scale_scalar(value[1], sy)

    if isinstance(entity, Move2DIR):
        return replace(
            entity, source=reflect_contour(entity.source, sx, sy), offset=point(entity.offset)
        )
    assert isinstance(entity, ContourIR)
    return replace(
        entity,
        vertices=tuple(replace(v, point=point(v.point)) for v in entity.vertices),
        segments=tuple(
            replace(s, through=point(s.through))
            if isinstance(s, ArcThroughSegmentIR)
            else s
            for s in entity.segments
        ),
        position=point(entity.position),
    )
