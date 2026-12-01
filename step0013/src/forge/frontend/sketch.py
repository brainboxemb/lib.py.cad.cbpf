"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from contextvars import ContextVar, Token
from copy import copy
from dataclasses import replace
from types import TracebackType
from typing import Self

from forge.shared.diagnostics import ForgeError
from forge.frontend.authoring import register
from forge.frontend.shapes.shape import Shape
from forge.shared.geometry.direction import Direction
from forge.shared.geometry.plane import Plane
from forge.ir.extrude import ExtrudeIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import (
    Boolean2DIR,
    Circle2DIR,
    ProfileIR,
    ProfileMoveIR,
    Rectangle2DIR,
    SketchIR,
)

_ACTIVE: ContextVar[Sketch | None] = ContextVar("active_sketch", default=None)


class Sketch:
    """Collect ordered 2D entities in a single authoring context."""

    def __init__(self, name: str = "Sketch", plane: Plane = Plane.XY) -> None:
        """Create a named sketch on a standard plane.

        Args:
            name: User-facing sketch name.
            plane: Local coordinate plane.
        """
        SketchIR(name, plane, ())
        self._name = name
        self._plane = plane
        self._entities: list[Rectangle2DIR | Circle2DIR] = []
        self._intent: SketchIR | None = None
        self._token: Token[Sketch | None] | None = None
        self._used = False

    def __enter__(self) -> Sketch:
        """Start the single authoring scope."""
        if self._used or _ACTIVE.get() is not None:
            raise _scope_error("Nested or reused Sketch context.")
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
                self._intent = SketchIR(self._name, self._plane, tuple(self._entities))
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
        self, distance: float | tuple[float, float], *, dir: Direction | None = None
    ) -> Shape:
        """Extrude this completed planar source into a solid.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            dir: Optional explicit direction; BOTH means total thickness.

        Returns:
            A new solid preserving the authored extrusion intent.
        """
        result = Shape(ShapeIR(ExtrudeIR(self.to_ir(), distance, dir)))
        register(result, self)
        return result

    def _append(self, entity: Rectangle2DIR | Circle2DIR) -> int:
        self._entities.append(entity)
        return len(self._entities) - 1

    def _move(self, index: int, x: float, y: float) -> None:
        if _ACTIVE.get() is not self:
            raise _scope_error("Entity can only move in its active owner Sketch.")
        if (
            isinstance(x, bool)
            or isinstance(y, bool)
            or not isinstance(x, (int, float))
            or not isinstance(y, (int, float))
        ):
            raise ForgeError(
                "INVALID_TRANSLATION",
                "Expected numeric XY offsets.",
                "model_definition",
            )
        entity = self._entities[index]
        px, py = entity.position
        self._entities[index] = replace(entity, position=(px + x, py + y))


class Shape2D:
    """Independent planar value or handle owned by an explicit sketch.

    Outside a sketch, transformations return new values. Inside an active
    sketch, movement updates the registered entity in place.
    """

    def __init__(self, entity: ProfileIR) -> None:
        """Register a primitive only when an explicit sketch is active."""
        self._owner = _ACTIVE.get()
        self._index: int | None = None
        self._entity = entity
        if self._owner is not None:
            if not isinstance(entity, (Rectangle2DIR, Circle2DIR)):
                raise _scope_error("Use planar Boolean expressions outside Sketch.")
            self._index = self._owner._append(entity)
        else:
            register(self)

    def to_ir(self) -> ProfileIR:
        """Return the immutable value or successfully completed sketch entity."""
        if self._owner is None:
            return self._entity
        assert self._index is not None
        return self._owner.to_ir().entities[self._index]

    def move(self, x: float = 0, y: float = 0) -> Self:
        """Translate locally; return a new value unless owned by a sketch."""
        if self._owner is not None:
            assert self._index is not None
            self._owner._move(self._index, x, y)
            return self
        moved = ProfileMoveIR(self._entity, (x, y))
        result = copy(self)
        result._entity = moved
        register(result, self)
        return result

    def __add__(self, other: Shape2D) -> Shape2D:
        """Return the planar material union."""
        return self._boolean("join", other)

    def __or__(self, other: Shape2D) -> Shape2D:
        """Return the planar material union."""
        return self + other

    def __sub__(self, other: Shape2D) -> Shape2D:
        """Remove the right profile's material from the left."""
        return self._boolean("cut", other)

    def __and__(self, other: Shape2D) -> Shape2D:
        """Retain only material shared by both profiles."""
        return self._boolean("intersect", other)

    def extrude(
        self, distance: float | tuple[float, float], *, dir: Direction | None = None
    ) -> Shape:
        """Extrude this completed planar source into a solid.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            dir: Optional explicit direction; BOTH means total thickness.

        Returns:
            A new solid preserving the authored extrusion intent.
        """
        result = Shape(ShapeIR(ExtrudeIR(self.to_ir(), distance, dir)))
        register(result, self)
        return result

    def _boolean(self, operation: str, other: Shape2D) -> Shape2D:
        """Keep material expressions separate from contour collection."""
        if _ACTIVE.get() is not None:
            raise _scope_error("Use planar Boolean expressions outside Sketch.")
        if not isinstance(other, Shape2D):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected a 2D operand.", "model_definition"
            )
        result = Shape2D(Boolean2DIR(operation, self.to_ir(), other.to_ir()))
        register(result, self, other)
        return result


class Rectangle2D(Shape2D):
    """Create one centered rectangle, optionally in an active sketch."""

    def __init__(self, length: float, width: float) -> None:
        """Register a rectangle with positive local X and Y dimensions.

        Args:
            length: Local X size in mm.
            width: Local Y size in mm.
        """
        super().__init__(Rectangle2DIR(length, width))


class Circle2D(Shape2D):
    """Create one centered circle, optionally in an active sketch."""

    def __init__(self, *, d: float) -> None:
        """Register a circle.

        Args:
            d: Diameter in mm.
        """
        super().__init__(Circle2DIR(d))


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
