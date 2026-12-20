"""Construction of owner-local sketch pattern and mirror operations."""

from __future__ import annotations

from typing import TYPE_CHECKING

from cbpf.frontend.construction.sketch import _scope_error
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.pattern_inputs import rectangular_inputs
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    RectangularPatternIR,
    SketchMirrorIR,
)
from cbpf.shared.geometry.axis import Axis
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.frontend.shapes.shape2d import Shape2D
    from cbpf.frontend.sketches.sketch import OperationReference, Sketch


def sketch_linear_pattern(
    owner: Sketch,
    source: Shape2D | OperationReference,
    *,
    count: Scalar | None = None,
    spacing: Scalar | None = None,
    extent: Scalar | None = None,
    spacing_list: list[Scalar] | None = None,
    copy_at_end: bool = False,
    direction: Axis | Vector = Axis.X,
    alignment: str = "start",
    reversed: bool = False,
    auto_suppress: bool = False,
) -> OperationReference:
    """Construct and register a sketch-local linear row."""
    if spacing_list is not None and not isinstance(spacing_list, list):
        raise _scope_error("Expected a spacing list.")
    operation = RectangularPatternIR(
        owner._pattern_source(source),
        None if count is None else dimension_value(count),
        None if spacing is None else dimension_value(spacing),
        1,
        None,
        _pattern_direction(direction),
        None,
        alignment,
        "start",
        reversed,
        False,
        auto_suppress=auto_suppress,
        extent=None if extent is None else dimension_value(extent),
        spacing_list=(
            None
            if spacing_list is None
            else tuple(dimension_value(v) for v in spacing_list)
        ),
        copy_at_end=copy_at_end,
    )
    return owner._add_pattern(operation)


def sketch_rectangular_pattern(
    owner: Sketch,
    source: Shape2D | OperationReference,
    *,
    count: tuple[Scalar | None, Scalar | None] | None = None,
    spacing: Scalar | tuple[Scalar | None, Scalar | None] | None = None,
    extent: tuple[Scalar | None, Scalar | None] | None = None,
    spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None = None,
    copy_at_end: bool | tuple[bool, bool] = False,
    alignment: str | tuple[str, str] = "start",
    reversed: bool | tuple[bool, bool] = False,
    suppress: list[tuple[int, int]] | None = None,
) -> OperationReference:
    """Construct and register a sketch-local rectangular grid."""
    counts, pitches, extents, gaps, ends = rectangular_inputs(
        count,
        spacing,
        extent,
        spacing_list,
        copy_at_end,
        code="INVALID_SKETCH_CONTEXT",
    )
    align = alignment if isinstance(alignment, tuple) else (alignment, alignment)
    reverse = reversed if isinstance(reversed, tuple) else (reversed, reversed)
    if len(align) != 2 or len(reverse) != 2:
        raise _scope_error("Expected two values for each rectangular pattern pair.")
    # Retain the legacy shared-pitch command, but never inherit a derived
    # first-axis distance or discard an explicitly provided second pitch.
    inherit = (
        spacing is not None
        and not isinstance(spacing, tuple)
        and extents[0] is None
        and gaps[0] is None
        and not ends[0]
        and extents[1] is None
        and gaps[1] is None
        and not ends[1]
    )
    extended = any(value is not None for value in (*extents, *gaps)) or any(ends)
    operation = RectangularPatternIR(
        owner._pattern_source(source),
        counts[0],
        pitches[0],
        counts[1],
        None if inherit else pitches[1],
        (1, 0),
        (0, 1) if extended else None,
        align[0],
        align[1],
        reverse[0],
        reverse[1],
        () if suppress is None else tuple(suppress),
        extent=extents[0],
        spacing_list=gaps[0],
        copy_at_end=ends[0],
        extent2=extents[1],
        spacing_list2=gaps[1],
        copy_at_end2=ends[1],
    )
    return owner._add_pattern(operation)


def sketch_circular_pattern(
    owner: Sketch,
    source: Shape2D | OperationReference,
    *,
    count: Scalar,
    center: tuple[float, float] | None = None,
    angle: Scalar = 360,
    alignment: str = "start",
    reversed: bool = False,
) -> OperationReference:
    """Construct and register a sketch-local circular pattern."""
    operation = CircularPatternIR(
        owner._pattern_source(source),
        dimension_value(count),
        (0, 0) if center is None else center,
        dimension_value(angle),
        alignment,
        reversed,
    )
    return owner._add_pattern(operation)


def sketch_mirror(
    owner: Sketch, source: Shape2D | OperationReference, axis: Axis
) -> OperationReference:
    """Construct and register a sketch-local mirror."""
    if not isinstance(axis, Axis):
        raise _scope_error("Sketch mirror requires Axis.X or Axis.Y.")
    return owner._add_pattern(SketchMirrorIR(owner._pattern_source(source), axis.value))


def _pattern_direction(direction: Axis | Vector) -> tuple[float, float]:
    if direction is Axis.X:
        return (1, 0)
    if direction is Axis.Y:
        return (0, 1)
    if isinstance(direction, Vector) and direction.z == 0:
        x, y, _ = direction.unit_vector()
        return (x, y)
    raise _scope_error("Pattern direction must lie in the sketch plane.")
