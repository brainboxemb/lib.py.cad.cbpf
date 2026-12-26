"""Construction of sketch-local and solid pattern operations."""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

import cbpf.frontend.shapes.shape3d as material
from cbpf.frontend.authoring import require_owned
from cbpf.frontend.construction.sketch import _scope_error
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.pattern_inputs import rectangular_inputs
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.operations.history import is_pattern_source
from cbpf.ir.shape import BodyPatternIR, Shape3DIR
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    RectangularPatternIR,
    SketchMirrorIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis
from cbpf.shared.geometry.plane import Plane
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.frontend.features.feature import Feature
    from cbpf.frontend.primitives3d.hole import PlacedHole
    from cbpf.frontend.primitives3d.plastic import PlacedPlasticFeature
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


def solid_linear_pattern(
    body: Shape3D,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None = None,
    *,
    count: Scalar | None = None,
    spacing: Scalar | None = None,
    extent: Scalar | None = None,
    spacing_list: list[Scalar] | None = None,
    copy_at_end: bool = False,
    direction: Axis | Vector = Axis.X,
    alignment: str = "start",
    reversed: bool = False,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape3D:
    """Construct a linear body or applied operation pattern."""
    if spacing_list is not None and not isinstance(spacing_list, list):
        raise ForgeError(
            "INVALID_SHAPE_PATTERN", "Expected a spacing list.", "model_definition"
        )
    operation_refs = _solid_source(body, source, feature)
    return _commit_pattern(
        body,
        BodyPatternIR(
            body._intent,
            "linear",
            () if count is None else (dimension_value(count),),
            () if spacing is None else (dimension_value(spacing),),
            direction.unit_vector(),
            alignment=(alignment,),
            reversed=(reversed,),
            operation_refs=operation_refs,
            suppress=() if suppress is None else tuple(suppress),
            extent=None if extent is None else dimension_value(extent),
            spacing_list=(
                None
                if spacing_list is None
                else tuple(dimension_value(v) for v in spacing_list)
            ),
            copy_at_end=copy_at_end,
        ),
    )


def solid_rectangular_pattern(
    body: Shape3D,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None = None,
    *,
    count: tuple[Scalar | None, Scalar | None] | None = None,
    spacing: Scalar | tuple[Scalar | None, Scalar | None] | None = None,
    extent: tuple[Scalar | None, Scalar | None] | None = None,
    spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None = None,
    copy_at_end: bool | tuple[bool, bool] = False,
    plane: Plane = Plane.XY,
    alignment: str | tuple[str, str] = "start",
    reversed: bool | tuple[bool, bool] = False,
    feature: Feature | None = None,
    suppress: list[tuple[int, int]] | None = None,
) -> Shape3D:
    """Construct a rectangular body or applied operation pattern."""
    if not isinstance(plane, Plane):
        raise ForgeError("INVALID_SHAPE_PATTERN", "Expected Plane.", "model_definition")
    counts, pitches, extents, gaps, ends = rectangular_inputs(
        count,
        spacing,
        extent,
        spacing_list,
        copy_at_end,
        code="INVALID_SHAPE_PATTERN",
    )
    align = alignment if isinstance(alignment, tuple) else (alignment, alignment)
    reverse = reversed if isinstance(reversed, tuple) else (reversed, reversed)
    axes = {
        Plane.XY: (Axis.X, Axis.Y),
        Plane.XZ: (Axis.X, Axis.Z),
        Plane.YZ: (Axis.Y, Axis.Z),
    }
    first, second = axes[plane]
    operation_refs = _solid_source(body, source, feature)
    return _commit_pattern(
        body,
        BodyPatternIR(
            body._intent,
            "rectangular",
            counts,
            pitches,
            first.unit_vector(),
            second.unit_vector(),
            alignment=align,
            reversed=reverse,
            operation_refs=operation_refs,
            suppress=() if suppress is None else tuple(suppress),
            extent=extents[0],
            spacing_list=gaps[0],
            copy_at_end=ends[0],
            extent2=extents[1],
            spacing_list2=gaps[1],
            copy_at_end2=ends[1],
        ),
    )


def solid_circular_pattern(
    body: Shape3D,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None = None,
    *,
    count: Scalar,
    angle: Scalar = 360,
    axis: Axis | Vector = Axis.Z,
    alignment: str = "start",
    reversed: bool = False,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape3D:
    """Construct a circular body or applied operation pattern."""
    operation_refs = _solid_source(body, source, feature)
    return _commit_pattern(
        body,
        BodyPatternIR(
            body._intent,
            "circular",
            (dimension_value(count),),
            (),
            axis.unit_vector(),
            angle=dimension_value(angle),
            alignment=(alignment,),
            reversed=(reversed,),
            operation_refs=operation_refs,
            suppress=() if suppress is None else tuple(suppress),
        ),
    )


def solid_path_pattern(
    body: Shape3D,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None = None,
    *,
    path: Sketch,
    count: Scalar,
    spacing: Scalar,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape3D:
    """Construct a path pattern retaining the completed sketch."""
    from cbpf.frontend.sketches.sketch import Sketch

    if not isinstance(path, Sketch):
        raise ForgeError(
            "INVALID_SHAPE_PATTERN",
            "Expected a completed Sketch path.",
            "model_definition",
        )
    body._require_scalar_result()
    require_owned(body, path)
    operation_refs = _solid_source(body, source, feature)
    intent = BodyPatternIR(
        body._intent,
        "path",
        (dimension_value(count),),
        (dimension_value(spacing),),
        (1, 0, 0),
        operation_refs=operation_refs,
        suppress=() if suppress is None else tuple(suppress),
        path=path.to_ir(),
    )
    prepared = Shape3DIR(intent)
    return material._commit_application((prepared,), body, path)


def _solid_source(
    body: Shape3D,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None,
    feature: Feature | None,
) -> tuple[int, ...] | None:
    """Resolve either public handle to the same exact operation offsets."""
    body._require_scalar_result()
    if source is None and feature is None:
        return None
    if source is not None and feature is not None:
        raise ForgeError(
            "INVALID_FEATURE",
            "Pass an applied source, or a named feature, not both.",
            "model_definition",
        )
    targets = (
        (feature._configuration_target(),)
        if feature is not None
        else body._applied_sources(source)
    )
    return body._intent.operations.offsets(targets, eligible=is_pattern_source)


def _commit_pattern(body: Shape3D, intent: BodyPatternIR) -> Shape3D:
    """Commit the original body pattern result through the existing transaction."""
    body._require_scalar_result()
    require_owned(body)
    prepared = Shape3DIR(intent)
    return material._commit_application((prepared,), body)


def _pattern_direction(direction: Axis | Vector) -> tuple[float, float]:
    if direction is Axis.X:
        return (1, 0)
    if direction is Axis.Y:
        return (0, 1)
    if isinstance(direction, Vector) and direction.z == 0:
        x, y, _ = direction.unit_vector()
        return (x, y)
    raise _scope_error("Pattern direction must lie in the sketch plane.")
