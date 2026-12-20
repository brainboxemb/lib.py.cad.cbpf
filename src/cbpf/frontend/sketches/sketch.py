"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from dataclasses import dataclass
from types import TracebackType
from typing import TYPE_CHECKING

from cbpf.frontend.authoring import atomic_registration, register, require_owned
from cbpf.frontend.axis_line import AxisLine
from cbpf.frontend.construction.path import PathBuilder
from cbpf.frontend.construction.sketch import SketchBuilder, _scope_error, active_sketch
from cbpf.frontend.operations.extrusion import (
    ExtentSide,
    create_extrusion,
    extrusion_distance,
)
from cbpf.frontend.operations.pattern import (
    sketch_circular_pattern,
    sketch_linear_pattern,
    sketch_mirror,
    sketch_rectangular_pattern,
)
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
    ProfileSelectionIR,
    selectable_grid,
)
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import Face, Reference
from cbpf.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from cbpf.ir.sketch import Shape2DIR, SketchIR
from cbpf.ir.sketch_pattern import LocalSourceIR, SketchOperationIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.plane import ConstructionPlane, Plane
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.frontend.primitives2d.path import Path2D
    from cbpf.frontend.shapes.shape2d import Shape2D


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
        self._builder: SketchBuilder | None = SketchBuilder(
            name, plane, offset=offset, origin=origin, rotation=rotation
        )
        self._intent: SketchIR | None = None

    def __enter__(self) -> Sketch:
        """Start the single authoring scope."""
        if self._builder is None:
            raise _scope_error("Nested or reused Sketch context.")
        self._builder.enter(self)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Commit only a successfully completed sketch; restore scope."""
        builder = self._active_builder()
        try:
            if exc_type is None:
                completed = builder.finish()
                with atomic_registration():
                    self._intent = completed
                    register(self)
        except BaseException:
            self._intent = None
            raise
        finally:
            builder.leave()
            self._builder = None

    def to_ir(self) -> SketchIR:
        """Return the completed immutable sketch.

        Raises:
            ForgeError: The context has not successfully completed.
        """
        if self._intent is None:
            raise _scope_error("Complete the Sketch context first.")
        return self._intent

    def chain(self, *, start: tuple[Scalar, Scalar]) -> PathBuilder:
        """Start one connected open chain within this standalone sketch."""
        if active_sketch() is not self:
            raise _scope_error("Chain requires an active empty standalone Sketch.")
        builder = self._active_builder()
        builder.require_empty_chain()
        chain = PathBuilder(self, start)
        builder.chain = chain
        return chain

    def line(
        self, *, start: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar]
    ) -> Path2D:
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
    ) -> Shape3D:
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
        return create_solid(SheetBaseIR(blank, rule), self)

    def extrude(
        self,
        distance: Scalar | tuple[ExtentSide, ExtentSide] | None = None,
        *,
        through_all: bool = False,
        dir: Direction | None = None,
        name: str | None = None,
        profiles: list[tuple[float, float]] | ProfileSelection | None = None,
        taper_deg: Scalar = 0,
        start_offset: Scalar = 0,
        from_object: Plane | ConstructionPlane | None = None,
        to_next: bool = False,
    ) -> Shape3D:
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
            An extrusion Shape3D, including separate independent text solids,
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
        if isinstance(profiles, ProfileSelection):
            if profiles._owner is not self:
                raise _scope_error("Profile selection belongs to another Sketch.")
            selection = profiles._intent
        elif profiles is not None:
            if not isinstance(profiles, list):
                raise _scope_error(
                    "Expected a list of profile points or grid selection."
                )
            selection = PointProfileSelectionIR(tuple(profiles))
        return create_extrusion(
            self.to_ir(),
            self,
            extent,
            dir=dir,
            name=name,
            through_all=through_all,
            selection=selection,
            taper_deg=taper_deg,
            start_offset=start_offset,
            from_object=from_object,
            to_next=to_next,
        )

    def revolve(
        self,
        *,
        axis: Axis | AxisLine,
        angle: Scalar = 360,
        sym: bool = False,
        name: str | None = None,
    ) -> Shape3D:
        """Revolve a completed closed profile around a coplanar axis.

        Args:
            axis: Owner-local principal direction through a positioned sketch
                origin, or an explicit coplanar AxisLine.
            angle: Positive sweep in degrees, at most 360; may be symbolic.
            sym: Split the total sweep equally either side of the sketch.
            name: Optional name of a new standalone body.

        Returns:
            A Shape3D, usable directly in an explicit join or cut.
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
        return create_solid(
            RevolveIR(source, line, dimension_value(angle), sym), self, name=name
        )

    def linear_pattern(
        self,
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
        return sketch_linear_pattern(
            self,
            source,
            count=count,
            spacing=spacing,
            extent=extent,
            spacing_list=spacing_list,
            copy_at_end=copy_at_end,
            direction=direction,
            alignment=alignment,
            reversed=reversed,
            auto_suppress=auto_suppress,
        )

    def rectangular_pattern(
        self,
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
        return sketch_rectangular_pattern(
            self,
            source,
            count=count,
            spacing=spacing,
            extent=extent,
            spacing_list=spacing_list,
            copy_at_end=copy_at_end,
            alignment=alignment,
            reversed=reversed,
            suppress=suppress,
        )

    def circular_pattern(
        self,
        source: Shape2D | OperationReference,
        *,
        count: Scalar,
        center: tuple[float, float] | None = None,
        angle: Scalar = 360,
        alignment: str = "start",
        reversed: bool = False,
    ) -> OperationReference:
        """Repeat sketch geometry around a fixed local center."""
        return sketch_circular_pattern(
            self,
            source,
            count=count,
            center=center,
            angle=angle,
            alignment=alignment,
            reversed=reversed,
        )

    def mirror(
        self, source: Shape2D | OperationReference, axis: Axis
    ) -> OperationReference:
        """Return only reflected copies across a local X or Y axis."""
        return sketch_mirror(self, source, axis)

    def _pattern_source(self, source: Shape2D | OperationReference) -> LocalSourceIR:
        from cbpf.frontend.shapes.shape2d import Shape2D

        if active_sketch() is not self:
            raise _scope_error("Patterns must be authored inside the owning Sketch.")
        builder = self._active_builder()
        if isinstance(source, OperationReference):
            if source._owner is self and 0 <= source._index < builder.operation_count:
                return LocalSourceIR("operation", source._index)
        elif isinstance(source, Shape2D) and source._owner is self:
            assert source._index is not None
            return LocalSourceIR("entity", source._index)
        raise _scope_error("Pattern source must belong to this Sketch.")

    def _add_pattern(self, operation: SketchOperationIR) -> OperationReference:
        index = self._active_builder().append_operation(operation)
        return OperationReference(self, index)

    def _resolve_operation(self, index: int) -> SketchOperationIR:
        if self._intent is not None:
            operations = self._intent.operations
            if type(index) is not int or not 0 <= index < len(operations):
                raise _scope_error("Expected an operation in this Sketch.")
            return operations[index]
        return self._active_builder().resolve_operation(index)

    def _append(self, entity: Shape2DIR) -> int:
        return self._active_builder().append_entity(entity)

    def _resolve_entity(self, index: int) -> Shape2DIR:
        if self._intent is not None:
            return self._intent.entity_source(index)
        return self._active_builder().resolve_entity(index)

    def _replace_entity(self, index: int, entity: Shape2DIR) -> None:
        if active_sketch() is not self:
            raise _scope_error("Entity can only change in its active owner Sketch.")
        self._active_builder().replace_entity(index, entity)

    def _move(self, index: int, x: float | ScalarIR, y: float | ScalarIR) -> None:
        if active_sketch() is not self:
            raise _scope_error("Entity can only move in its active owner Sketch.")
        self._active_builder().move_entity(index, x, y)

    def _active_builder(self) -> SketchBuilder:
        if active_sketch() is not self or self._builder is None:
            raise _scope_error("Sketch requires its active owner.")
        return self._builder


@dataclass(frozen=True, eq=False)
class OperationReference:
    """Owner-local reference to an authored sketch-level operation."""

    _owner: Sketch
    _index: int

    def select(self, indices: list[tuple[int, int]]) -> ProfileSelection:
        """Select initial normal grid positions for extrusion."""
        return self._selection(indices, exclude=False)

    def exclude(self, indices: list[tuple[int, int]]) -> ProfileSelection:
        """Select remaining initial normal grid positions for extrusion."""
        return self._selection(indices, exclude=True)

    def _selection(
        self, indices: list[tuple[int, int]], *, exclude: bool
    ) -> ProfileSelection:
        selectable_grid(
            self._owner._resolve_operation(self._index),
            lambda index: self._owner._resolve_entity(index).entity_geometry(),
        )
        return ProfileSelection(
            self._owner, PatternProfileSelectionIR(self._index, tuple(indices), exclude)
        )


@dataclass(frozen=True, eq=False)
class ProfileSelection:
    """Owner-local selection for a subsequent sketch extrusion."""

    _owner: Sketch
    _intent: ProfileSelectionIR
