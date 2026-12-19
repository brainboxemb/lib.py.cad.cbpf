"""Authored planar operations and their coordinate calculations."""

from dataclasses import dataclass, replace

from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.operations.history import (
    MoveIR,
    OperandCollection,
    OperandReference,
    OperationIR,
)
from cbpf.ir.primitives2d.contour import ContourIR
from cbpf.ir.primitives2d.profile import Entity2DIR, validate_position
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis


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


@dataclass(frozen=True)
class Copy2DIR(Shape2DIR, OperationIR):
    """Independent copy retaining the original contour expression."""

    source: Shape2DIR

    def __post_init__(self) -> None:
        """Keep the existing closed-contour copy scope."""
        _require_contour_source(self.source)

    def entity_geometry(self) -> ContourIR:
        """Calculate an independent contour without changing its source."""
        entity = self.source.entity_geometry()
        assert isinstance(entity, ContourIR)
        return entity.reflected(1, 1)

    def is_profile_expression(self) -> bool:
        """A copied closed contour remains a material profile."""
        return True

    def operands(self) -> OperandCollection:
        """Retain the source without inheriting its receiver history."""
        return OperandCollection((OperandReference("source", self.source),))

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored copy and its original source."""
        return {"type": "copy2d", "source": self.source.to_dict()}


@dataclass(frozen=True)
class Mirror2DIR(Shape2DIR, OperationIR):
    """Reflect a closed contour about a local Cartesian axis."""

    source: Shape2DIR
    axis: Axis

    def __post_init__(self) -> None:
        """Validate the existing contour and planar-axis scope."""
        _require_contour_source(self.source)
        if not isinstance(self.axis, Axis) or self.axis is Axis.Z:
            raise ForgeError(
                "INVALID_CONTOUR",
                "Contour mirror requires Axis.X or Axis.Y.",
                "model_definition",
            )

    def entity_geometry(self) -> ContourIR:
        """Calculate the reflected contour while retaining its authored source."""
        entity = self.source.entity_geometry()
        assert isinstance(entity, ContourIR)
        return entity.reflected(
            -1 if self.axis is Axis.Y else 1, -1 if self.axis is Axis.X else 1
        )

    def is_profile_expression(self) -> bool:
        """Reflection preserves the closed material profile."""
        return True

    def operands(self) -> OperandCollection:
        """Expose the exact source and mirror axis."""
        return OperandCollection(
            (
                OperandReference("source", self.source),
                OperandReference("axis", self.axis),
            )
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize the operation rather than calculated coordinates."""
        return {
            "type": "mirror2d",
            "source": self.source.to_dict(),
            "axis": self.axis.value,
        }

    def _history_source(self) -> Shape2DIR:
        """Continue the history of the reflected contour."""
        return self.source


def reflect_contour(entity: Shape2DIR, sx: int, sy: int) -> Shape2DIR:
    """Preserve the current frontend representation until it stores operations."""
    if isinstance(entity, Move2DIR):
        return replace(
            entity,
            source=reflect_contour(entity.source, sx, sy),
            offset=(
                scale_scalar(entity.offset[0], sx),
                scale_scalar(entity.offset[1], sy),
            ),
        )
    assert isinstance(entity, ContourIR)
    return entity.reflected(sx, sy)


def contour_definition(source: object) -> ContourIR | None:
    """Read the original contour and its member names without calculating geometry."""
    while isinstance(source, (Move2DIR, Copy2DIR, Mirror2DIR)):
        source = source.source
    return source if isinstance(source, ContourIR) else None


def contour_reference_source(source: Shape2DIR) -> Shape2DIR:
    """Keep member identity across moves but not across copies or reflections."""
    while isinstance(source, Move2DIR):
        source = source.source
    return source


def _require_contour_source(source: Shape2DIR) -> None:
    """Check the original definition without evaluating calculated geometry."""
    if contour_definition(source) is None:
        raise ForgeError(
            "INVALID_CONTOUR", "Expected a closed contour.", "model_definition"
        )
