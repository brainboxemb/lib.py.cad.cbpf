"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import dataclass, replace
from types import TracebackType
from typing import TYPE_CHECKING

from forge.frontend.authoring import register, require_owned
from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives3d.shape import Shape
from forge.ir.extrude import ExtrudeIR
from forge.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
    ProfileSelectionIR,
)
from forge.ir.scalar import ScalarIR, add_scalar
from forge.ir.shape import Face, Reference, ShapeIR
from forge.ir.sketch import Circle2DIR, ContourIR, Rectangle2DIR, SketchIR
from forge.ir.sketch_pattern import (
    CircularPatternIR,
    PatternSourceIR,
    RectangularPatternIR,
    SketchMirrorIR,
    SketchOperationIR,
)
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.axis import Axis
from forge.shared.geometry.direction import Direction
from forge.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from forge.frontend.primitives2d.shape import Shape2D


_ACTIVE: ContextVar[Sketch | None] = ContextVar("active_sketch", default=None)


class Sketch:
    """Collect ordered 2D entities in a single authoring context."""

    def __init__(
        self, name: str = "Sketch", plane: Plane | Reference | Face = Plane.XY
    ) -> None:
        """Create a named sketch on a plane, object datum or native face.

        Args:
            name: User-facing sketch name.
            plane: Local coordinate plane.
        """
        SketchIR(name, plane, ())
        if isinstance(plane, (Reference, Face)):
            require_owned(plane.owner)
        self._name = name
        self._plane = plane
        self._entities: list[Rectangle2DIR | Circle2DIR | ContourIR] = []
        self._patterns: list[SketchOperationIR] = []
        self._intent: SketchIR | None = None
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
                self._intent = SketchIR(
                    self._name,
                    self._plane,
                    tuple(self._entities),
                    tuple(self._patterns),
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

    def extrude(
        self,
        distance: Scalar | tuple[float, float] | None = None,
        *,
        through_all: bool = False,
        dir: Direction | None = None,
        name: str | None = None,
        profiles: list[tuple[float, float]] | SketchProfileSelection | None = None,
    ) -> Shape:
        """Extrude this completed planar source into a solid.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            through_all: Deferred through extent for a same-source subtraction.
            dir: Optional explicit direction; BOTH means total thickness.
            name: Optional authored body name.
            profiles: Exact local XY points or an owner-local grid selection.

        Returns:
            An extrusion Shape, or a deferred through-all tool for subtraction.
        """
        require_owned(self)
        if through_all and name is not None:
            raise ForgeError(
                "INVALID_EXTRUDE",
                "A through-all tool cannot have a name.",
                "model_definition",
            )
        extent = (
            distance
            if distance is None or isinstance(distance, tuple)
            else dimension_value(distance)
        )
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
                ExtrudeIR(self.to_ir(), extent, dir, through_all, selection), name=name
            )
        )
        register(result, self)
        return result

    def rectangular_pattern(
        self,
        source: Shape2D | SketchPattern,
        *,
        count: Scalar,
        spacing: Scalar,
        count2: Scalar = 1,
        spacing2: Scalar | None = None,
        direction: Axis | tuple[float, float] = Axis.X,
        direction2: Axis | tuple[float, float] | None = None,
        alignment: str = "right",
        alignment2: str = "right",
        reversed: bool = False,
        reversed2: bool = False,
        suppress: list[tuple[int, int]] | None = None,
    ) -> SketchPattern:
        """Repeat sketch geometry in a native associative rectangular grid."""
        operation = RectangularPatternIR(
            self._pattern_source(source),
            dimension_value(count),
            dimension_value(spacing),
            dimension_value(count2),
            None if spacing2 is None else dimension_value(spacing2),
            _pattern_direction(direction),
            None if direction2 is None else _pattern_direction(direction2),
            alignment,
            alignment2,
            reversed,
            reversed2,
            () if suppress is None else tuple(suppress),
        )
        return self._add_pattern(operation)

    def circular_pattern(
        self,
        source: Shape2D | SketchPattern,
        *,
        count: Scalar,
        center: tuple[float, float] | None = None,
        angle: Scalar = 360,
        alignment: str = "right",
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
        """Create native symmetric copies across a sketch-local X or Y axis."""
        if not isinstance(axis, Axis):
            raise _scope_error("Sketch mirror requires Axis.X or Axis.Y.")
        return self._add_pattern(
            SketchMirrorIR(self._pattern_source(source), axis.value)
        )

    def _pattern_source(self, source: Shape2D | SketchPattern) -> PatternSourceIR:
        from forge.frontend.primitives2d.shape import Shape2D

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

    def _append(self, entity: Rectangle2DIR | Circle2DIR | ContourIR) -> int:
        self._entities.append(entity)
        return len(self._entities) - 1

    def _move(self, index: int, x: float | ScalarIR, y: float | ScalarIR) -> None:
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


@dataclass(frozen=True, eq=False)
class SketchPattern:
    """Handle for a source and its generated sketch curves."""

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


def _pattern_direction(direction: Axis | tuple[float, float]) -> tuple[float, float]:
    if direction is Axis.X:
        return (1, 0)
    if direction is Axis.Y:
        return (0, 1)
    if isinstance(direction, tuple):
        return direction
    raise _scope_error("Pattern direction must lie in the sketch plane.")


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
