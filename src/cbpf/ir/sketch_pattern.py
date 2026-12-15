"""Neutral sketch copy operations, with owner-local source references."""

import math
from dataclasses import dataclass, field

from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class PatternSourceIR:
    """Reference an authored entity or preceding pattern result by local index."""

    index: int
    pattern: bool = False

    def __post_init__(self) -> None:
        """Reject invalid indices and source kinds."""
        if (
            type(self.index) is not int
            or self.index < 0
            or type(self.pattern) is not bool
        ):
            raise _invalid("Expected a nonnegative local source index.")

    def to_dict(self) -> dict[str, object]:
        """Serialize the semantic reference, never native curve IDs."""
        return {"kind": "pattern" if self.pattern else "entity", "index": self.index}


@dataclass(frozen=True)
class RectangularPatternIR:
    """Associative grid, including its original source."""

    source: PatternSourceIR
    count: float | ScalarIR | None = field(metadata={"unit_role": ""})
    spacing: float | ScalarIR | None
    count2: float | ScalarIR = field(metadata={"unit_role": ""})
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

    def __post_init__(self) -> None:
        """Validate count, pitch, and sketch-local direction contracts."""
        if type(self.auto_suppress) is not bool:
            raise _invalid("Automatic suppression must be boolean.")
        if self.auto_suppress and (
            self.source.pattern
            or self.count2 != 1
            or self.spacing2 is not None
            or self.direction2 is not None
            or self.suppress
        ):
            raise _invalid("Automatic suppression requires one original linear row.")
        _alignment(self.alignment, self.reversed)
        _alignment(self.alignment2, self.reversed2)
        if (
            self.extent is not None
            or self.spacing_list is not None
            or self.copy_at_end
        ) and (
            self.count2 != 1
            or self.spacing2 is not None
            or self.direction2 is not None
            or self.suppress
            or self.auto_suppress
        ):
            raise _invalid("Distance modes require a linear row without suppression.")
        shape = self.initial_shape
        if math.prod(shape) > 500:
            raise _invalid("A grid may contain at most 500 instances.")
        if self.spacing2 is not None:
            _nonzero(self.spacing2)
        _direction(self.direction)
        if self.direction2 is not None:
            _direction(self.direction2)
            ax, ay = self.direction
            bx, by = self.direction2
            if math.isclose(ax * by - ay * bx, 0, abs_tol=1e-12):
                raise _invalid("Pattern directions must not be parallel.")
        validate_grid_indices(self.suppress, shape)
        if self.suppress and self.source.pattern:
            raise _invalid("Suppression needs one original circle source.")
        if (
            self.suppress
            and self.alignment == self.alignment2 == "center"
            and shape[0] % 2 == shape[1] % 2 == 1
            and (shape[0] // 2, shape[1] // 2) in self.suppress
        ):
            raise _invalid("The original seed cannot be suppressed.")

    @property
    def initial_row(self) -> tuple[tuple[float, ...], float | None]:
        """Evaluate the first direction for initial result and selection checks."""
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
    def initial_shape(self) -> tuple[int, int]:
        """Return the initial original-inclusive grid shape."""
        return len(self.initial_row[0]), _count(self.count2)

    def to_dict(self) -> dict[str, object]:
        """Retain authored grid intent."""
        result: dict[str, object] = {
            "type": "rectangular_pattern",
            "source": self.source.to_dict(),
            "spacing": None if self.spacing is None else dimension_dict(self.spacing),
            "count2": dimension_dict(self.count2),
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
class CircularPatternIR:
    """Associative angular copies around a fixed sketch-local center."""

    source: PatternSourceIR
    count: float | ScalarIR = field(metadata={"unit_role": ""})
    center: tuple[float, float]
    angle: float | ScalarIR = field(metadata={"unit_role": "deg"})
    alignment: str
    reversed: bool

    def __post_init__(self) -> None:
        """Validate angular extent and original-inclusive count."""
        if _count(self.count) < 2:
            raise _invalid("Circular patterns require at least two instances.")
        if abs(_nonzero(self.angle)) > 360:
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
class SketchMirrorIR:
    """Constrained copies across one sketch-local principal axis."""

    source: PatternSourceIR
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


SketchOperationIR = RectangularPatternIR | CircularPatternIR | SketchMirrorIR


def axis_multipliers(count: int, alignment: str, reversed: bool) -> tuple[int, ...]:
    """Return original-first signed station indices for an aligned row."""
    if alignment == "center":
        indices = tuple((i + 1) // 2 if i % 2 else -(i // 2) for i in range(count))
    else:
        sign = 1 if alignment == "start" else -1
        indices = tuple(sign * i for i in range(count))
    return tuple(-i for i in indices) if reversed else indices


def linear_row(
    count: float | ScalarIR | None,
    spacing: float | ScalarIR | None,
    extent: float | ScalarIR | None,
    spacing_list: tuple[float | ScalarIR, ...] | None,
    copy_at_end: bool,
    alignment: str,
    reversed: bool,
    *,
    code: str,
) -> tuple[tuple[float, ...], float | None]:
    """Evaluate initial logical stations, with a pitch only for uniform modes.

    These values validate initial membership; the backend receives authored
    expressions and owns subsequent model recomputation.
    """

    def invalid(message: str) -> ForgeError:
        return ForgeError(code, message, "model_definition")

    def positive(value: float | ScalarIR) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float, ScalarIR)):
            raise invalid("Expected a positive scalar distance.")
        try:
            result = float(scalar_value(value))
        except OverflowError as error:
            raise invalid("Expected a finite positive distance.") from error
        if not math.isfinite(result) or result <= 0:
            raise invalid("Expected a finite positive distance.")
        return result

    if type(copy_at_end) is not bool:
        raise invalid("Copy at end must be boolean.")
    if alignment not in ("start", "center", "end") or type(reversed) is not bool:
        raise invalid("Invalid alignment or reversal.")
    if count is None:
        if spacing is None or extent is None or spacing_list is not None:
            raise invalid("Omit count only with spacing and extent.")
        pitch, length = positive(spacing), positive(extent)
        sides = 2 if alignment == "center" else 1
        reach = length / sides
        tolerance = 1e-9 * max(length, 1)
        if pitch > reach + tolerance:
            raise invalid("Spacing exceeds the available extent.")
        fit = (reach + tolerance) / pitch
        if not math.isfinite(fit) or fit * sides >= 501:
            raise invalid("Pattern count must be an integer from 1 to 500.")
        intervals = math.floor(fit)
        extra = copy_at_end and reach - intervals * pitch > tolerance
        instances = 1 + sides * (intervals + int(extra))
        if not 1 <= instances <= 500:
            raise invalid("Pattern count must be an integer from 1 to 500.")
        multipliers = axis_multipliers(instances, alignment, reversed)
        outer = intervals + 1
        return (
            tuple(
                math.copysign(reach, i) if extra and abs(i) == outer else i * pitch
                for i in multipliers
            ),
            None,
        )
    if isinstance(count, bool) or not isinstance(count, (int, float, ScalarIR)):
        raise invalid("Expected a scalar count.")
    try:
        quantity = float(scalar_value(count))
    except OverflowError as error:
        raise invalid("Pattern count must be an integer from 1 to 500.") from error
    if (
        not math.isfinite(quantity)
        or not quantity.is_integer()
        or not 1 <= quantity <= 500
    ):
        raise invalid("Pattern count must be an integer from 1 to 500.")
    instances = int(quantity)
    if copy_at_end:
        raise invalid("Copy at end requires spacing and extent without count.")
    multipliers = axis_multipliers(instances, alignment, reversed)
    if spacing_list is None:
        pitch = linear_pitch(count, spacing, extent, code=code)
        return tuple(i * pitch for i in multipliers), pitch
    if spacing is not None or extent is not None:
        raise invalid("A spacing list replaces spacing and extent.")
    if not isinstance(spacing_list, tuple) or not 1 <= len(spacing_list) <= 500:
        raise invalid("Expected a nonempty spacing list of at most 500 distances.")
    gaps = tuple(positive(value) for value in spacing_list)
    reach_by_index = [0.0]
    for i in range(max(abs(i) for i in multipliers)):
        reach_by_index.append(reach_by_index[-1] + gaps[i % len(gaps)])
    if not math.isfinite(reach_by_index[-1]):
        raise invalid("Pattern distance is not finite.")
    return tuple(math.copysign(reach_by_index[abs(i)], i) for i in multipliers), None


def linear_pitch(
    count: float | ScalarIR,
    spacing: float | ScalarIR | None,
    extent: float | ScalarIR | None,
    *,
    code: str,
) -> float:
    """Validate a distance choice and evaluate the initial physical pitch.

    A count-one extent has no gap; return zero for numeric position checks,
    never as an authored or runtime spacing expression.
    """
    if (spacing is None) == (extent is None):
        raise ForgeError(
            code, "Specify exactly one of spacing or extent.", "model_definition"
        )
    distance = spacing if extent is None else extent
    if isinstance(distance, bool) or not isinstance(distance, (int, float, ScalarIR)):
        raise ForgeError(code, "Expected a scalar distance.", "model_definition")
    value = float(scalar_value(distance))
    if not math.isfinite(value) or value == 0 or (extent is not None and value < 0):
        raise ForgeError(code, "Invalid pattern distance.", "model_definition")
    if extent is None:
        return value
    instances = scalar_value(count)
    return 0 if instances == 1 else value / (instances - 1)


def validate_grid_indices(
    indices: tuple[tuple[int, int], ...], shape: tuple[int, int]
) -> None:
    """Validate initial zero-based indices without observing native identity."""
    for index in indices:
        if (
            not isinstance(index, tuple)
            or len(index) != 2
            or any(type(value) is not int for value in index)
            or not 0 <= index[0] < shape[0]
            or not 0 <= index[1] < shape[1]
        ):
            raise _invalid("Expected an in-range zero-based grid index.")
    if len(set(indices)) != len(indices):
        raise _invalid("Repeated grid index.")


def grid_origin_index(count: int, alignment: str, reversed: bool) -> int:
    """Locate the original in ascending physical grid-index order."""
    index = {"start": 0, "center": (count - 1) // 2, "end": count - 1}[alignment]
    return count - 1 - index if reversed else index


def _count(value: float | ScalarIR) -> int:
    result = _nonzero(value)
    if not 1 <= result <= 500 or not result.is_integer():
        raise _invalid("Pattern count must be an integer from 1 to 500.")
    return int(result)


def _nonzero(value: float | ScalarIR) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float, ScalarIR)):
        raise _invalid("Expected a scalar.")
    result = float(scalar_value(value))
    if not math.isfinite(result) or result == 0:
        raise _invalid("Expected a finite nonzero scalar.")
    return result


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
