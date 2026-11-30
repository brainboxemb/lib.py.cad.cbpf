"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import replace
from types import TracebackType
from typing import Self

from forge.diagnostics import ForgeError
from forge.geometry.plane import Plane
from forge.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR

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
    """Handle for one authored entity in its owning Sketch."""

    def move(self, x: float = 0, y: float = 0) -> Self:
        """Move this entity in the active sketch's local coordinates.

        Args:
            x: Relative local X offset in mm.
            y: Relative local Y offset in mm.

        Returns:
            This same entity handle.
        """
        self._owner._move(self._index, x, y)
        return self

    def __init__(self, entity: Rectangle2DIR | Circle2DIR) -> None:
        owner = _ACTIVE.get()
        if owner is None:
            raise _scope_error("Create 2D entities inside a Sketch context.")
        self._owner = owner
        self._index = owner._append(entity)


class Rectangle2D(Shape2D):
    """Create one centered rectangle in the active sketch."""

    def __init__(self, length: float, width: float) -> None:
        """Register a rectangle with positive local X and Y dimensions.

        Args:
            length: Local X size in mm.
            width: Local Y size in mm.
        """
        super().__init__(Rectangle2DIR(length, width))


class Circle2D(Shape2D):
    """Create one centered circle in the active sketch."""

    def __init__(self, *, d: float) -> None:
        """Register a circle.

        Args:
            d: Diameter in mm.
        """
        super().__init__(Circle2DIR(d))


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
