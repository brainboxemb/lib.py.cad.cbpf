"""Common planar shape operations and sketch-owned entity handles."""

from __future__ import annotations

from copy import copy
from typing import Self

from cbpf.frontend.authoring import register, require_owned
from cbpf.frontend.construction.sketch import _scope_error, active_sketch
from cbpf.frontend.operations.extrusion import extrude_planar
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape import Shape
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.sketch import (
    Boolean2DIR,
    Entity2DIR,
    Move2DIR,
    Shape2DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.contour_reference import ProfileReference
from cbpf.shared.geometry.direction import Direction


class Shape2D(Shape):
    """Independent planar value or handle owned by an explicit sketch.

    Outside a sketch, transformations return new values. Inside an active
    sketch, movement updates the registered entity in place.
    """

    _entity: Shape2DIR

    def __init__(self, entity: Shape2DIR) -> None:
        """Register a primitive only when an explicit sketch is active."""
        self._owner = active_sketch()
        self._index: int | None = None
        if self._owner is not None:
            if not isinstance(entity, Entity2DIR):
                raise _scope_error("Use planar Boolean expressions outside Sketch.")
            self._index = self._owner._append(entity)
        else:
            self._entity = entity
            register(self)

    def to_ir(self) -> Shape2DIR:
        """Return the immutable value or successfully completed sketch entity."""
        if self._owner is None:
            return self._entity
        assert self._index is not None
        return self._owner.to_ir().entity_source(self._index)

    @property
    def profile(self) -> ProfileReference:
        """Reference this entity for selection of its extruded boundaries."""
        return ProfileReference(self.to_ir())

    def move(self, x: Scalar = 0, y: Scalar = 0) -> Self:
        """Translate locally; return a new value unless owned by a sketch."""
        dx, dy = dimension_value(x), dimension_value(y)
        if self._owner is not None:
            assert self._index is not None
            self._owner._move(self._index, dx, dy)
            return self
        require_owned(self)
        moved = Move2DIR(self._entity, (dx, dy))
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
        self,
        distance: Scalar | tuple[Scalar, Scalar],
        *,
        dir: Direction | None = None,
        name: str | None = None,
        taper_deg: Scalar = 0,
    ) -> Shape3D:
        """Extrude this completed planar source into a solid.

        Args:
            distance: Signed length or independent signed extent bounds in mm.
            dir: Optional explicit direction; BOTH means total thickness.
            name: Optional authored body name.
            taper_deg: Signed one-sided draft angle in degrees for a rectangle
                or circle; positive expands away from the starting plane.

        Returns:
            A new solid preserving the authored extrusion intent.
        """
        return extrude_planar(self, distance, dir=dir, name=name, taper_deg=taper_deg)

    def _current_entity(self) -> Shape2DIR:
        """Resolve the current authored expression without keeping a second copy."""
        if self._owner is None:
            return self._entity
        assert self._index is not None
        return self._owner._resolve_entity(self._index)

    def _boolean(self, operation: str, other: Shape2D) -> Shape2D:
        """Keep material expressions separate from contour collection."""
        if active_sketch() is not None:
            raise _scope_error("Use planar Boolean expressions outside Sketch.")
        if not isinstance(other, Shape2D):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected a 2D operand.", "model_definition"
            )
        require_owned(self, other)
        result = Shape2D(Boolean2DIR(operation, self.to_ir(), other.to_ir()))
        register(result, self, other)
        return result
