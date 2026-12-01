"""Scoped authoring of one native-independent sketch."""

from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import replace
from types import TracebackType

from forge.frontend.authoring import register, require_owned
from forge.frontend.parameters import Scalar, dimension_value
from forge.frontend.primitives3d.shape import Shape
from forge.ir.extrude import ExtrudeIR
from forge.ir.scalar import ScalarIR, add_scalar
from forge.ir.shape import Face, Reference, ShapeIR
from forge.ir.sketch import Circle2DIR, ContourIR, Rectangle2DIR, SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.direction import Direction
from forge.shared.geometry.plane import Plane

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
        self,
        distance: Scalar | tuple[float, float] | None = None,
        *,
        through_all: bool = False,
        dir: Direction | None = None,
        name: str | None = None,
    ) -> Shape:
        """Extrude this completed planar source into a solid.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            through_all: Deferred through extent for a same-source subtraction.
            dir: Optional explicit direction; BOTH means total thickness.
            name: Optional authored body name.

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
        result = Shape(
            ShapeIR(ExtrudeIR(self.to_ir(), extent, dir, through_all), name=name)
        )
        register(result, self)
        return result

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


def active_sketch() -> Sketch | None:
    """Return the current sketch scope, if any."""
    return _ACTIVE.get()


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
