"""Original-inclusive pattern quantities independent of geometry ownership."""

import math

from cbpf.ir.dimensions import positive_dimension
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.shared.diagnostics import ForgeError, invalid_dimension


def pattern_scalar(
    value: float | ScalarIR,
    *,
    code: str,
    signed: bool = False,
    dimension_name: str | None = None,
) -> float:
    """Validate an initial pitch or other nonzero scalar without freezing it.

    A named positive dimension retains the existing dimension diagnostic.
    Signed quantities validate their magnitude and preserve their sign.
    """
    initial = scalar_value(value)
    negative = (
        signed
        and isinstance(initial, (int, float))
        and not isinstance(initial, bool)
        and initial < 0
    )
    try:
        magnitude = positive_dimension(
            -initial if negative else initial, dimension_name or "pattern quantity"
        )
    except ForgeError as error:
        if dimension_name is not None:
            if (
                signed
                and isinstance(initial, (int, float))
                and not isinstance(initial, bool)
            ):
                raise invalid_dimension(dimension_name, "finite and nonzero") from error
            raise
        if isinstance(initial, bool) or not isinstance(initial, (int, float)):
            message = "Expected a scalar."
        elif signed:
            message = "Expected a finite nonzero scalar."
        else:
            message = "Invalid pattern distance."
        raise ForgeError(code, message, "model_definition") from error
    return -magnitude if negative else magnitude


def pattern_count(
    value: float | ScalarIR,
    *,
    code: str,
    dimension_name: str | None = None,
) -> int:
    """Read the original-inclusive integer quantity shared by all domains."""
    result = pattern_scalar(
        value, code=code, signed=dimension_name is None, dimension_name=dimension_name
    )
    if not 1 <= result <= 500 or not result.is_integer():
        label = "Count" if dimension_name is not None else "Pattern count"
        raise ForgeError(
            code, f"{label} must be an integer from 1 to 500.", "model_definition"
        )
    return int(result)


def pattern_counts(values: tuple[float | ScalarIR, ...], *, code: str) -> list[int]:
    """Validate each axis and the total original-inclusive grid quantity."""
    counts = [pattern_count(value, code=code) for value in values]
    if math.prod(counts) > 500:
        raise ForgeError(
            code, "A grid may contain at most 500 instances.", "model_definition"
        )
    return counts


def linear_pitch(
    count: float | ScalarIR,
    spacing: float | ScalarIR | None,
    extent: float | ScalarIR | None,
    *,
    code: str,
) -> float:
    """Evaluate the existing linear distance choice for initial position checks.

    A count-one extent has no gap; return zero only for numerical inspection,
    never as an authored or runtime spacing expression.
    """
    if (spacing is None) == (extent is None):
        raise ForgeError(
            code, "Specify exactly one of spacing or extent.", "model_definition"
        )
    distance = spacing if extent is None else extent
    if isinstance(distance, bool) or not isinstance(distance, (int, float, ScalarIR)):
        raise ForgeError(code, "Expected a scalar distance.", "model_definition")
    try:
        value = pattern_scalar(distance, code=code, signed=extent is None)
    except ForgeError as error:
        if error.code != code:
            raise
        raise ForgeError(
            code, "Invalid pattern distance.", "model_definition"
        ) from error
    if extent is None:
        return value
    instances = scalar_value(count)
    return 0 if instances == 1 else value / (instances - 1)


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
        return pattern_scalar(value, code=code)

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
    instances = pattern_count(count, code=code)
    if copy_at_end:
        raise invalid("Copy at end requires spacing and extent without count.")
    multipliers = axis_multipliers(instances, alignment, reversed)
    if spacing_list is None:
        pitch = linear_pitch(instances, spacing, extent, code=code)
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


def validate_grid_indices(
    indices: tuple[tuple[int, int], ...], shape: tuple[int, int], *, code: str
) -> None:
    """Validate initial zero-based indices, independent of source identity."""
    for index in indices:
        if (
            not isinstance(index, tuple)
            or len(index) != 2
            or any(type(value) is not int for value in index)
            or not 0 <= index[0] < shape[0]
            or not 0 <= index[1] < shape[1]
        ):
            raise ForgeError(
                code, "Expected an in-range zero-based grid index.", "model_definition"
            )
    if len(set(indices)) != len(indices):
        raise ForgeError(code, "Repeated grid index.", "model_definition")


def grid_origin_index(
    count: int, alignment: str, reversed: bool, *, pitch: float = 1
) -> int:
    """Locate the original in ascending physical grid-index order.

    The initial pitch sign affects physical ordering, not the authored
    reversal or the symbolic command fields.
    """
    index = {"start": 0, "center": (count - 1) // 2, "end": count - 1}[alignment]
    return count - 1 - index if physical_reversal(reversed, pitch) else index


def physical_reversal(reversed: bool, pitch: float) -> bool:
    """Combine the authored direction reversal with the initial pitch sign."""
    return reversed != (pitch < 0)
