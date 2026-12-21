"""Neutral sketch copy operations, with owner-local source references."""

from __future__ import annotations

import math
from abc import abstractmethod
from dataclasses import dataclass, field
from typing import Literal

from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.operations.history import OperandCollection, OperandReference, OperationIR
from cbpf.ir.pattern_quantities import (
    grid_origin_index,
    linear_row,
    pattern_count,
    pattern_counts,
    pattern_scalar,
    validate_grid_indices,
)
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.scalar import ScalarIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class LocalSourceIR:
    """Reference an authored entity or preceding sketch operation by local index."""

    kind: Literal["entity", "operation"]
    index: int

    def __post_init__(self) -> None:
        """Reject invalid indices and source kinds."""
        if (
            type(self.index) is not int
            or self.index < 0
            or self.kind not in ("entity", "operation")
        ):
            raise _invalid("Expected a nonnegative local source index.")

    def resolve(
        self,
        entities: tuple[Shape2DIR, ...],
        operations: tuple[SketchOperationIR, ...],
        *,
        before: int,
    ) -> Shape2DIR | SketchOperationIR:
        """Resolve the exact entity or an earlier operation in this owner."""
        limit = before if self.kind == "operation" else len(entities)
        if self.index >= limit:
            raise _invalid("Pattern source must precede operation.")
        return (
            operations[self.index] if self.kind == "operation" else entities[self.index]
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize the semantic reference, never native curve IDs."""
        return {"kind": self.kind, "index": self.index}


class SketchOperationIR(OperationIR):
    """Common contract for authored sketch-local copy operations."""

    source: LocalSourceIR

    def operands(self) -> OperandCollection:
        """Expose the local source address retained by the authored operation."""
        return OperandCollection((OperandReference("source", self.source),))

    def allows_copy_as_source(self) -> bool:
        """Retain the existing eligibility for a subsequent copy operation."""
        return True

    def validate_source(self, source: Shape2DIR | SketchOperationIR) -> None:
        """Validate the source resolved by the owning sketch."""
        if isinstance(source, SketchOperationIR) and not source.allows_copy_as_source():
            raise _invalid("Copying a suppressed grid is not yet supported.")

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Serialize the authored operation and its local source."""
        ...


@dataclass(frozen=True)
class RectangularPatternIR(SketchOperationIR):
    """Associative grid, including its original source."""

    source: LocalSourceIR
    count: float | ScalarIR | None = field(metadata={"unit_role": ""})
    spacing: float | ScalarIR | None
    count2: float | ScalarIR | None = field(metadata={"unit_role": ""})
    spacing2: float | ScalarIR | None
    direction: tuple[float, float]
    direction2: tuple[float, float] | None
    alignment: str
    alignment2: str
    reversed: bool
    reversed2: bool
    suppress: tuple[tuple[int, int], ...] = ()
    auto_suppress: bool = False
    extent: float | ScalarIR | None = None
    spacing_list: tuple[float | ScalarIR, ...] | None = None
    copy_at_end: bool = False
    extent2: float | ScalarIR | None = None
    spacing_list2: tuple[float | ScalarIR, ...] | None = None
    copy_at_end2: bool = False

    def allows_copy_as_source(self) -> bool:
        """A grid with omitted positions is not an eligible copy source."""
        return not self.suppress

    def validate_source(self, source: Shape2DIR | SketchOperationIR) -> None:
        """Keep the existing circle-only seed rule for omitted positions."""
        if self.suppress and (
            self.source.kind == "operation"
            or not isinstance(source, Shape2DIR)
            or not isinstance(source.entity_geometry(), Circle2DIR)
        ):
            raise _invalid("Suppression currently requires one circle seed.")
        super().validate_source(source)

    @property
    def initial_row(self) -> tuple[tuple[float, ...], float | None]:
        """Evaluate original-first stations without changing authored intent."""
        return linear_row(
            self.count,
            self.spacing,
            self.extent,
            self.spacing_list,
            self.copy_at_end,
            self.alignment,
            self.reversed,
            code="INVALID_SKETCH_PATTERN",
        )

    @property
    def initial_row2(self) -> tuple[tuple[float, ...], float | None]:
        """Evaluate the second direction, including the legacy inherited pitch."""
        spacing = self.spacing2
        if (
            spacing is None
            and self.extent2 is None
            and self.spacing_list2 is None
            and self.copy_at_end2 is False
        ):
            if (
                self.extent is None
                and self.spacing_list is None
                and not self.copy_at_end
            ):
                spacing = self.spacing
            elif self.count2 == 1 and not isinstance(self.count2, bool):
                return (0,), self.initial_row[1] or 0
        return linear_row(
            self.count2,
            spacing,
            self.extent2,
            self.spacing_list2,
            self.copy_at_end2,
            self.alignment2,
            self.reversed2,
            code="INVALID_SKETCH_PATTERN",
        )

    @property
    def initial_shape(self) -> tuple[int, int]:
        """Return the initial original-inclusive grid shape."""
        first, second = pattern_counts(
            (len(self.initial_row[0]), len(self.initial_row2[0])),
            code="INVALID_SKETCH_PATTERN",
        )
        return first, second

    def __post_init__(self) -> None:
        """Validate count, pitch, and sketch-local direction contracts."""
        if type(self.auto_suppress) is not bool:
            raise _invalid("Automatic suppression must be boolean.")
        if self.auto_suppress and (
            self.source.kind == "operation"
            or self.count2 != 1
            or self.spacing2 is not None
            or self.direction2 is not None
            or self.suppress
            or self.extent is not None
            or self.spacing_list is not None
            or self.copy_at_end
            or self.extent2 is not None
            or self.spacing_list2 is not None
            or self.copy_at_end2
        ):
            raise _invalid("Automatic suppression requires one original linear row.")
        _alignment(self.alignment, self.reversed)
        _alignment(self.alignment2, self.reversed2)
        _, pitch = self.initial_row
        _, pitch2 = self.initial_row2
        count, count2 = self.initial_shape
        _direction(self.direction)
        if self.direction2 is not None:
            _direction(self.direction2)
            ax, ay = self.direction
            bx, by = self.direction2
            if math.isclose(ax * by - ay * bx, 0, abs_tol=1e-12):
                raise _invalid("Pattern directions must not be parallel.")
        validate_grid_indices(
            self.suppress, (count, count2), code="INVALID_SKETCH_PATTERN"
        )
        if self.suppress:
            if self.source.kind == "operation":
                raise _invalid("Suppression needs one original circle source.")
            original = (
                grid_origin_index(
                    count, self.alignment, self.reversed, pitch=pitch or 0
                ),
                grid_origin_index(
                    count2, self.alignment2, self.reversed2, pitch=pitch2 or 0
                ),
            )
            if original in self.suppress:
                raise _invalid("The original seed cannot be suppressed.")

    def to_dict(self) -> dict[str, object]:
        """Retain native-independent grid intent."""
        result: dict[str, object] = {
            "type": "rectangular_pattern",
            "source": self.source.to_dict(),
            "spacing": None if self.spacing is None else dimension_dict(self.spacing),
            "spacing2": (
                None if self.spacing2 is None else dimension_dict(self.spacing2)
            ),
            "direction": list(self.direction),
            "direction2": None if self.direction2 is None else list(self.direction2),
            "alignment": self.alignment,
            "alignment2": self.alignment2,
            "reversed": self.reversed,
            "reversed2": self.reversed2,
        }
        if self.count is not None:
            result["count"] = dimension_dict(self.count)
        if self.count2 is not None:
            result["count2"] = dimension_dict(self.count2)
        if self.extent2 is not None:
            result["extent2"] = dimension_dict(self.extent2)
        if self.spacing_list2 is not None:
            result["spacing_list2"] = [dimension_dict(v) for v in self.spacing_list2]
        if self.copy_at_end2:
            result["copy_at_end2"] = True
        if self.spacing_list is not None:
            result["spacing_list"] = [dimension_dict(v) for v in self.spacing_list]
        if self.copy_at_end:
            result["copy_at_end"] = True
        if self.suppress:
            result["suppress"] = [list(index) for index in self.suppress]
        if self.auto_suppress:
            result["auto_suppress"] = True
        if self.extent is not None:
            result["extent"] = dimension_dict(self.extent)
        return result


@dataclass(frozen=True)
class CircularPatternIR(SketchOperationIR):
    """Associative angular copies around a fixed sketch-local center."""

    source: LocalSourceIR
    count: float | ScalarIR = field(metadata={"unit_role": ""})
    center: tuple[float, float]
    angle: float | ScalarIR = field(metadata={"unit_role": "deg"})
    alignment: str
    reversed: bool

    def __post_init__(self) -> None:
        """Validate angular extent and original-inclusive count."""
        if pattern_count(self.count, code="INVALID_SKETCH_PATTERN") < 2:
            raise _invalid("Circular patterns require at least two instances.")
        angle = pattern_scalar(self.angle, code="INVALID_SKETCH_PATTERN", signed=True)
        if abs(angle) > 360:
            raise _invalid("Circular angle must not exceed 360 degrees.")
        if (
            not isinstance(self.center, tuple)
            or len(self.center) != 2
            or not all(_finite(value) for value in self.center)
        ):
            raise _invalid("Expected a fixed finite XY center.")
        _alignment(self.alignment, self.reversed)

    def to_dict(self) -> dict[str, object]:
        """Retain angular and scalar dependencies."""
        return {
            "type": "circular_pattern",
            "source": self.source.to_dict(),
            "count": dimension_dict(self.count),
            "center": list(self.center),
            "angle": dimension_dict(self.angle),
            "alignment": self.alignment,
            "reversed": self.reversed,
        }


@dataclass(frozen=True)
class SketchMirrorIR(SketchOperationIR):
    """Constrained copies across one sketch-local principal axis."""

    source: LocalSourceIR
    axis: str

    def __post_init__(self) -> None:
        """Require one in-plane axis."""
        if self.axis not in ("X", "Y"):
            raise _invalid("Sketch mirror requires the local X or Y axis.")

    def to_dict(self) -> dict[str, object]:
        """Preserve the mirror intent."""
        return {
            "type": "sketch_mirror",
            "source": self.source.to_dict(),
            "axis": self.axis,
        }


def _finite(value: object) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _direction(value: tuple[float, float]) -> None:
    if (
        not isinstance(value, tuple)
        or len(value) != 2
        or not all(_finite(item) for item in value)
        or math.hypot(*value) == 0
    ):
        raise _invalid("Expected a fixed nonzero sketch-local direction.")


def _alignment(value: str, reverse: bool) -> None:
    if value not in ("start", "center", "end") or type(reverse) is not bool:
        raise _invalid(
            "Expected start, center or end alignment and a boolean reversal."
        )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_PATTERN", message, "model_definition")
