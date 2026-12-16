"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import dataclass, replace
from types import TracebackType
from typing import TYPE_CHECKING

from cbpf.frontend.authoring import register, require_owned
from cbpf.frontend.axis_line import AxisLine
from cbpf.frontend.bodies.shape import Shape
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.coordinates import Point, point2d
from cbpf.frontend.extrusion import ExtentSide, extrusion_distance, reference_plane
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.pattern_inputs import rectangular_inputs
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.primitives2d.contour import LineSegmentIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR, TangentArcSegmentIR
from cbpf.ir.primitives2d.profile import numeric_point
from cbpf.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
    ProfileSelectionIR,
)
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.ir.scalar import ScalarIR, add_scalar
from cbpf.ir.shape import Face, Reference, ShapeIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetContourFlangeIR, SheetRuleIR
from cbpf.ir.sketch import SketchEntityIR, SketchIR
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    PatternSourceIR,
    RectangularPatternIR,
    SketchMirrorIR,
    SketchOperationIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.plane import ConstructionPlane, Plane
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.frontend.primitives2d.shape import Shape2D


_ACTIVE: ContextVar[Sketch | None] = ContextVar("active_sketch", default=None)


class Sketch:
    """Collect ordered 2D entities in a single authoring context."""

    def __init__(
        self,
        name: str = "Sketch",
        plane: Plane | ConstructionPlane | Reference | Face = Plane.XY,
        *,
        offset: Scalar = 0,
        origin: tuple[Scalar, Scalar, Scalar] | None = None,
        rotation: tuple[float, float, float] | None = None,
    ) -> None:
        """Create a named sketch on a plane, object datum or native face.

        Args:
            name: User-facing sketch name.
            plane: Local coordinate plane.
            offset: Signed length along a standard plane normal.
            origin: Explicit owner-local XYZ coordinates in mm.
            rotation: Fixed owner-axis XYZ rotation in degrees, applied X, Y, Z.
        """
        self._offset = dimension_value(offset)
        self._origin: (
            tuple[float | ScalarIR, float | ScalarIR, float | ScalarIR] | None
        ) = None
        if origin is not None:
            if not isinstance(origin, tuple) or len(origin) != 3:
                raise ForgeError(
                    "INVALID_SKETCH", "Expected an XYZ origin.", "model_definition"
                )
            x, y, z = origin
            self._origin = (dimension_value(x), dimension_value(y), dimension_value(z))
        self._rotation = rotation
        support = plane_intent(plane) if isinstance(plane, ConstructionPlane) else plane
        SketchIR(
            name,
            support,
            (),
            offset=self._offset,
            origin=self._origin,
            rotation=rotation,
        )
        if isinstance(plane, (Reference, Face)):
            require_owned(plane.owner)
        self._name = name
        self._plane = support
        self._entities: list[SketchEntityIR] = []
        self._patterns: list[SketchOperationIR] = []
        self._intent: SketchIR | None = None
        self._chain: SketchChain | None = None
        self._token: Token[Sketch | None] | None = None
        self._used = False

    def __enter__(self) -> Sketch:
        """Start the single authoring scope."""
        if self._used or _ACTIVE.get() is not None:
            raise _scope_error("Nested or reused Sketch context.")
        if isinstance(self._plane, (Reference, Face)):
            require_owned(self._plane.owner)
        self._used = True
        self._token = _ACTIVE.set(self)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Freeze only a successfully completed sketch; restore scope."""
        assert self._token is not None
        try:
            if exc_type is None:
                chain = None
                if self._chain is not None:
                    chain = self._chain._intent
                    if chain is None:
                        raise _scope_error(
                            "Finish the open chain before leaving Sketch."
                        )
                self._intent = SketchIR(
                    self._name,
                    self._plane,
                    tuple(self._entities),
                    tuple(self._patterns),
                    self._offset,
                    self._origin,
                    self._rotation,
                    open_chain=chain,
                )
                register(self)
        finally:
            _ACTIVE.reset(self._token)
            self._token = None

    def to_ir(self) -> SketchIR:
        """Return the completed immutable sketch.

        Raises:
            ForgeError: The context has not successfully completed.
        """
        if self._intent is None:
            raise _scope_error("Complete the Sketch context first.")
        return self._intent

    def chain(self, *, start: tuple[Scalar, Scalar]) -> SketchChain:
        """Start one connected open chain within this standalone sketch."""
        if (
            _ACTIVE.get() is not self
            or self._chain is not None
            or self._entities
            or self._patterns
            or not isinstance(self._plane, Plane)
            or self._origin is not None
            or self._rotation is not None
        ):
            raise _scope_error("Chain requires an active empty standalone Sketch.")
        self._chain = SketchChain(self, start)
        return self._chain

    def line(
        self, *, start: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar]
    ) -> OpenSketchChain:
        """Author one straight line using the existing open-chain lifecycle.

        Args:
            start: Initial local XY point in mm.
            end: Final local XY point in mm.

        Returns:
            The finished owner-local line.
        """
        return self.chain(start=start).line_to(end).finish()

    def sheet_metal(
        self,
        *,
        thickness: Scalar,
        bend_radius: Scalar,
        k_factor: Scalar = 0.5,
        rule_name: str = "Forge Sheet",
    ) -> Shape:
        """Create a native sheet from one completed standalone XY blank.

        Args:
            thickness: Positive sheet thickness in mm.
            bend_radius: Positive default inside bend radius in mm.
            k_factor: Neutral-axis ratio strictly between zero and one.
            rule_name: Explicit native sheet rule name.

        Returns:
            The authored native sheet body.
        """
        require_owned(self)
        blank = self.to_ir()
        rule = SheetRuleIR(
            rule_name,
            dimension_value(thickness),
            dimension_value(bend_radius),
            dimension_value(k_factor),
        )
        result = Shape(ShapeIR(SheetBaseIR(blank, rule)))
        register(result, self)
        return result

    def extrude(
        self,
        distance: Scalar | tuple[ExtentSide, ExtentSide] | None = None,
        *,
        through_all: bool = False,
        dir: Direction | None = None,
        name: str | None = None,
        profiles: list[tuple[float, float]] | SketchProfileSelection | None = None,
        taper_deg: Scalar = 0,
        start_offset: Scalar = 0,
        from_object: Plane | ConstructionPlane | None = None,
        to_next: bool = False,
    ) -> Shape:
        """Extrude a completed sketch into solid geometry.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            through_all: Deferred through extent for a same-source subtraction.
            start_offset: Signed distance along the sketch normal from the start.
            from_object: Reusable plane defining the start.
            to_next: Stop at the next body in the chosen direction.
            dir: Optional explicit direction; BOTH means total thickness.
            name: Optional authored body name.
            profiles: Exact closed regions containing local XY points, or an
                owner-local grid selection.
            taper_deg: Signed draft angle in degrees; positive expands away
                from the start plane. Nonzero taper requires a finite one-sided
                rectangle or circle without pattern or region selection.

        Returns:
            An extrusion Shape, including separate independent text solids,
            or a deferred through-all tool for subtraction.
        """
        require_owned(self)
        if (
            through_all
            or (isinstance(distance, tuple) and any(side is None for side in distance))
        ) and name is not None:
            raise ForgeError(
                "INVALID_EXTRUDE",
                "A through-all tool cannot have a name.",
                "model_definition",
            )
        extent = extrusion_distance(distance)
        selection: ProfileSelectionIR | None = None
        if isinstance(profiles, SketchProfileSelection):
            if profiles._owner is not self:
                raise _scope_error("Profile selection belongs to another Sketch.")
            selection = profiles._intent
        elif profiles is not None:
            if not isinstance(profiles, list):
                raise _scope_error(
                    "Expected a list of profile points or grid selection."
                )
            selection = PointProfileSelectionIR(tuple(profiles))
        result = Shape(
            ShapeIR(
                ExtrudeIR(
                    self.to_ir(),
                    extent,
                    dir,
                    through_all,
                    selection,
                    dimension_value(taper_deg),
                    start_offset=dimension_value(start_offset),
                    from_object=(
                        reference_plane(from_object)
                        if from_object is not None
                        else None
                    ),
                    to_next=to_next,
                ),
                name=name,
            )
        )
        register(result, self)
        return result

    def revolve(
        self,
        *,
        axis: Axis | AxisLine,
        angle: Scalar = 360,
        sym: bool = False,
        name: str | None = None,
    ) -> Shape:
        """Revolve a completed closed profile around a coplanar axis.

        Args:
            axis: Owner-local principal direction through a positioned sketch
                origin, or an explicit coplanar AxisLine.
            angle: Positive sweep in degrees, at most 360; may be symbolic.
            sym: Split the total sweep equally either side of the sketch.
            name: Optional name of a new standalone body.

        Returns:
            A Shape, usable directly in an explicit join or cut.
        """
        require_owned(self)
        source = self.to_ir()
        if isinstance(axis, Axis):
            positioned = (
                isinstance(source.plane, ConstructionPlaneIR)
                or source.origin is not None
                or source.rotation is not None
            )
            origin = source.standard_origin() if positioned else (0, 0, 0)
            line = AxisLineIR(origin, axis.unit_vector())
        elif isinstance(axis, AxisLine):
            line = axis._intent
        else:
            raise ForgeError(
                "INVALID_REVOLVE", "Expected Axis or AxisLine.", "model_definition"
            )
        result = Shape(
            ShapeIR(
                RevolveIR(source, line, dimension_value(angle), sym),
                name=name,
            )
        )
        register(result, self)
        return result

    def linear_pattern(
        self,
        source: Shape2D | SketchPattern,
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
    ) -> SketchPattern:
        """Repeat sketch geometry along one local in-plane direction.

        Args:
            source: Earlier geometry in this Sketch.
            count: Original-inclusive number of instances, or omit with spacing and extent.
            spacing: Distance between adjacent instances in mm.
            extent: Total first-to-last distance in mm.
            spacing_list: Cyclic list of gaps in mm, with count.
            copy_at_end: Add an exact endpoint with spacing and extent.
            direction: Local Axis.X, Axis.Y or nonzero planar Vector.
            alignment: Start, center or end position of the original.
            reversed: Reverse the direction.
            auto_suppress: Suppress its exclusive applied cut on later zero count.
                Initial count must still be positive.

        Returns:
            Handle to the associative row and its original source.
        """
        if spacing_list is not None and not isinstance(spacing_list, list):
            raise _scope_error("Expected a spacing list.")
        operation = RectangularPatternIR(
            self._pattern_source(source),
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
        return self._add_pattern(operation)

    def rectangular_pattern(
        self,
        source: Shape2D | SketchPattern,
        *,
        count: tuple[Scalar | None, Scalar | None] | None = None,
        spacing: Scalar | tuple[Scalar | None, Scalar | None] | None = None,
        extent: tuple[Scalar | None, Scalar | None] | None = None,
        spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None = None,
        copy_at_end: bool | tuple[bool, bool] = False,
        alignment: str | tuple[str, str] = "start",
        reversed: bool | tuple[bool, bool] = False,
        suppress: list[tuple[int, int]] | None = None,
    ) -> SketchPattern:
        """Repeat geometry along the two orthogonal local sketch axes.

        Args:
            source: Earlier geometry in this Sketch.
            count: Original-inclusive counts along X and Y; None for a derived count.
            spacing: Shared pitch or (X pitch, Y pitch) in mm.
            extent: Independent total spans in mm.
            spacing_list: Independent cyclic gap lists in mm.
            copy_at_end: Include exact endpoints for spacing/extent directions.
            alignment: Shared alignment or (X alignment, Y alignment).
            reversed: Shared reversal or (X reversal, Y reversal).
            suppress: Initial generated circle positions to omit, by (i, j).

        Returns:
            Handle to the associative grid and its original source.
        """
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
            self._pattern_source(source),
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
        return self._add_pattern(operation)

    def circular_pattern(
        self,
        source: Shape2D | SketchPattern,
        *,
        count: Scalar,
        center: tuple[float, float] | None = None,
        angle: Scalar = 360,
        alignment: str = "start",
        reversed: bool = False,
    ) -> SketchPattern:
        """Repeat sketch geometry around a fixed local center."""
        operation = CircularPatternIR(
            self._pattern_source(source),
            dimension_value(count),
            (0, 0) if center is None else center,
            dimension_value(angle),
            alignment,
            reversed,
        )
        return self._add_pattern(operation)

    def mirror(self, source: Shape2D | SketchPattern, axis: Axis) -> SketchPattern:
        """Return only native reflected copies across a local X or Y axis."""
        if not isinstance(axis, Axis):
            raise _scope_error("Sketch mirror requires Axis.X or Axis.Y.")
        return self._add_pattern(
            SketchMirrorIR(self._pattern_source(source), axis.value)
        )

    def _pattern_source(self, source: Shape2D | SketchPattern) -> PatternSourceIR:
        from cbpf.frontend.primitives2d.shape import Shape2D

        if _ACTIVE.get() is not self:
            raise _scope_error("Patterns must be authored inside the owning Sketch.")
        if isinstance(source, SketchPattern):
            if source._owner is self and 0 <= source._index < len(self._patterns):
                return PatternSourceIR(source._index, True)
        elif isinstance(source, Shape2D) and source._owner is self:
            assert source._index is not None
            return PatternSourceIR(source._index)
        raise _scope_error("Pattern source must belong to this Sketch.")

    def _add_pattern(self, operation: SketchOperationIR) -> SketchPattern:
        self._patterns.append(operation)
        return SketchPattern(self, len(self._patterns) - 1)

    def _append(self, entity: SketchEntityIR) -> int:
        if self._chain is not None:
            raise _scope_error("Cannot mix an open chain with closed entities.")
        self._entities.append(entity)
        return len(self._entities) - 1

    def _replace_entity(self, index: int, entity: SketchEntityIR) -> None:
        if _ACTIVE.get() is not self:
            raise _scope_error("Entity can only change in its active owner Sketch.")
        self._entities[index] = entity

    def _move(
        self, index: int, x: float | ScalarIR, y: float | ScalarIR
    ) -> SketchEntityIR:
        if _ACTIVE.get() is not self:
            raise _scope_error("Entity can only move in its active owner Sketch.")
        if (
            isinstance(x, bool)
            or isinstance(y, bool)
            or not isinstance(x, (int, float, ScalarIR))
            or not isinstance(y, (int, float, ScalarIR))
        ):
            raise ForgeError(
                "INVALID_TRANSLATION",
                "Expected numeric XY offsets.",
                "model_definition",
            )
        entity = self._entities[index]
        px, py = entity.position
        self._entities[index] = replace(
            entity, position=(add_scalar(px, x), add_scalar(py, y))
        )
        return self._entities[index]


class SketchChain:
    """Owner-local builder for one connected open sketch chain."""

    def __init__(self, owner: Sketch, start: tuple[Scalar, Scalar]) -> None:
        """Start the chain at an authored sketch-local point."""
        self._owner = owner
        self._points: list[Point] = [point2d(start)]
        self._segments: list[LineSegmentIR | TangentArcSegmentIR] = []
        self._intent: OpenChainIR | None = None

    def line_to(self, end: tuple[Scalar, Scalar]) -> SketchChain:
        """Append a straight segment to an absolute sketch-local point."""
        self._require_active()
        point = point2d(end)
        if numeric_point(point) == numeric_point(self._points[-1]):
            raise _scope_error("Open chain line must have nonzero length.")
        self._segments.append(LineSegmentIR(f"line{len(self._segments) + 1}"))
        self._points.append(point)
        return self

    def tangent_arc_to(self, end: tuple[Scalar, Scalar]) -> SketchChain:
        """Append a tangent arc after a line, with a fixed numeric endpoint."""
        self._require_active()
        point = point2d(end)
        if (
            not self._segments
            or not isinstance(self._segments[-1], LineSegmentIR)
            or any(isinstance(value, ScalarIR) for value in point)
        ):
            raise _scope_error(
                "Tangent arc requires a preceding line and fixed endpoint."
            )
        if numeric_point(point) == numeric_point(self._points[-1]):
            raise _scope_error("Open chain arc must have nonzero length.")
        self._segments.append(TangentArcSegmentIR(f"arc{len(self._segments) + 1}"))
        self._points.append(point)
        return self

    def finish(self) -> OpenSketchChain:
        """Freeze this chain without inventing a closing segment."""
        self._require_active()
        self._intent = OpenChainIR(tuple(self._points), tuple(self._segments))
        return OpenSketchChain(self._owner, self._intent)

    def _require_active(self) -> None:
        if (
            _ACTIVE.get() is not self._owner
            or self._owner._chain is not self
            or self._intent is not None
        ):
            raise _scope_error("Chain editing requires its active unfinished Sketch.")


@dataclass(frozen=True, eq=False)
class OpenSketchChain:
    """An exact completed chain owned by one standalone sketch."""

    _owner: Sketch
    _intent: OpenChainIR

    def contour_flange(
        self,
        *,
        distance: Scalar,
        thickness: Scalar,
        bend_radius: Scalar,
        k_factor: Scalar = 0.5,
        rule_name: str = "Forge Sheet",
        flip: bool = False,
        reverse: bool = False,
    ) -> Shape:
        """Create a native sheet along the open chain."""
        require_owned(self._owner)
        sketch = self._owner.to_ir()
        if sketch.open_chain is not self._intent:
            raise _scope_error("Contour flange requires the exact completed chain.")
        rule = SheetRuleIR(
            rule_name,
            dimension_value(thickness),
            dimension_value(bend_radius),
            dimension_value(k_factor),
        )
        result = Shape(
            ShapeIR(
                SheetContourFlangeIR(
                    sketch, rule, dimension_value(distance), flip, reverse
                )
            )
        )
        register(result, self._owner)
        return result


@dataclass(frozen=True, eq=False)
class SketchPattern:
    """Handle for repeated source-inclusive or mirror-copy sketch curves."""

    _owner: Sketch
    _index: int

    def select(self, indices: list[tuple[int, int]]) -> SketchProfileSelection:
        """Select initial normal grid positions for extrusion."""
        return SketchProfileSelection(
            self._owner, PatternProfileSelectionIR(self._index, tuple(indices))
        )

    def exclude(self, indices: list[tuple[int, int]]) -> SketchProfileSelection:
        """Select remaining initial normal grid positions for extrusion."""
        return SketchProfileSelection(
            self._owner, PatternProfileSelectionIR(self._index, tuple(indices), True)
        )


@dataclass(frozen=True, eq=False)
class SketchProfileSelection:
    """Owner-local selection for a subsequent sketch extrusion."""

    _owner: Sketch
    _intent: PatternProfileSelectionIR


def active_sketch() -> Sketch | None:
    """Return the current sketch scope, if any."""
    return _ACTIVE.get()


def _pattern_direction(direction: Axis | Vector) -> tuple[float, float]:
    if direction is Axis.X:
        return (1, 0)
    if direction is Axis.Y:
        return (0, 1)
    if isinstance(direction, Vector) and direction.z == 0:
        x, y, _ = direction.unit_vector()
        return (x, y)
    raise _scope_error("Pattern direction must lie in the sketch plane.")


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
