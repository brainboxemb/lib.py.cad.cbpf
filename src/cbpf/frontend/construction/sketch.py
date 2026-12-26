"""Temporary sketch construction and its single active owner scope."""

from __future__ import annotations

from contextvars import ContextVar, Token
from typing import TYPE_CHECKING

from cbpf.frontend.authoring import require_owned
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.primitives2d.path import PathIR
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import Face, Reference
from cbpf.ir.sketch import Move2DIR, Shape2DIR, SketchIR
from cbpf.ir.sketch_pattern import SketchOperationIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import ConstructionPlane, Plane

if TYPE_CHECKING:
    from cbpf.frontend.construction.path import PathBuilder
    from cbpf.frontend.sketches.sketch import Sketch


_ACTIVE: ContextVar[Sketch | None] = ContextVar("active_sketch", default=None)


class SketchBuilder:
    """Own mutable sketch inputs until one completed IR can be registered."""

    def __init__(
        self,
        name: str,
        plane: Plane | ConstructionPlane | Reference | Face,
        *,
        offset: Scalar,
        origin: tuple[Scalar, Scalar, Scalar] | None,
        rotation: tuple[float, float, float] | None,
    ) -> None:
        """Validate the workplane and initialize empty owner-local construction."""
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
        self._entities: list[Shape2DIR] = []
        self._operations: list[SketchOperationIR] = []
        self.chain: PathBuilder | None = None
        self._token: Token[Sketch | None] | None = None

    def enter(self, owner: Sketch) -> None:
        """Activate exactly this public sketch, without nesting."""
        if active_sketch() is not None or self._token is not None:
            raise _scope_error("Nested or reused Sketch context.")
        if isinstance(self._plane, (Reference, Face)):
            require_owned(self._plane.owner)
        self._token = _ACTIVE.set(owner)

    def leave(self) -> None:
        """Restore the prior scope even when completion failed."""
        assert self._token is not None
        _ACTIVE.reset(self._token)
        self._token = None

    def require_empty_chain(self) -> None:
        """Preserve the exclusive standalone open-chain construction rules."""
        if (
            self.chain is not None
            or self._entities
            or self._operations
            or not isinstance(self._plane, Plane)
            or self._origin is not None
            or self._rotation is not None
        ):
            raise _scope_error("Chain requires an active empty standalone Sketch.")

    def append_entity(self, entity: Shape2DIR) -> int:
        """Assign a stable owner-local entity index."""
        if self.chain is not None:
            raise _scope_error("Cannot mix an open chain with closed entities.")
        self._entities.append(entity)
        return len(self._entities) - 1

    def finish_path(self, builder: PathBuilder, path: PathIR) -> int:
        """Transfer one finished open path to the original entity collection."""
        if self.chain is not builder or self._entities or path.closed:
            raise _scope_error("Expected the active unfinished open chain.")
        self._entities.append(path)
        return 0

    def resolve_entity(self, index: int) -> Shape2DIR:
        """Read the current authored expression at its original index."""
        return self._entities[index]

    def replace_entity(self, index: int, entity: Shape2DIR) -> None:
        """Keep the original address while replacing its current expression."""
        self._entities[index] = entity

    def move_entity(self, index: int, x: float | ScalarIR, y: float | ScalarIR) -> None:
        """Retain a Move operation at the current entity address."""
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
        source = self.resolve_entity(index)
        if isinstance(source, PathIR) and not source.closed:
            raise _scope_error("Open chain cannot be repositioned.")
        self.replace_entity(index, Move2DIR(source, (x, y)))

    @property
    def operation_count(self) -> int:
        """Count sketch-level operations, independently of entity histories."""
        return len(self._operations)

    def resolve_operation(self, index: int) -> SketchOperationIR:
        """Read an existing operation in the temporary sketch collection."""
        if type(index) is not int or not 0 <= index < len(self._operations):
            raise _scope_error("Expected an operation in this Sketch.")
        return self._operations[index]

    def append_operation(self, operation: SketchOperationIR) -> int:
        """Assign an index in the separate sketch operation collection."""
        if self.chain is not None:
            raise _scope_error("Cannot mix an open chain with sketch patterns.")
        self._operations.append(operation)
        return len(self._operations) - 1

    def finish(self) -> SketchIR:
        """Validate one immutable sketch before publishing any result."""
        if self.chain is not None and not self.chain._finished:
            raise _scope_error("Finish the open chain before leaving Sketch.")
        return SketchIR(
            self._name,
            self._plane,
            tuple(self._entities),
            tuple(self._operations),
            self._offset,
            self._origin,
            self._rotation,
        )


def active_sketch() -> Sketch | None:
    """Return the single active sketch owner, if any."""
    return _ACTIVE.get()


def _scope_error(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_CONTEXT", message, "model_definition")
