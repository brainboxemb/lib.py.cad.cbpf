"""Public closed contour or exact sketch-owned open path."""

from __future__ import annotations

from collections.abc import Sequence
from copy import copy
from typing import TYPE_CHECKING, Self

from cbpf.frontend.authoring import register, require_owned
from cbpf.frontend.construction.path import PathBuilder, PathElement
from cbpf.frontend.construction.sketch import _scope_error, active_sketch
from cbpf.frontend.named_references import (
    NamedReferences,
    SegmentReference,
    VertexReference,
    segments,
    vertices,
)
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape2d import Shape2D
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.operations.profile import Copy2DIR, Mirror2DIR
from cbpf.ir.primitives2d.path import PathIR
from cbpf.ir.sheet_metal import SheetContourFlangeIR, SheetRuleIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis

if TYPE_CHECKING:
    from cbpf.frontend.sketches.sketch import Sketch


class Path2D(Shape2D):
    """A closed authored contour or a completed owner-local open path."""

    def __init__(self, elements: Sequence[PathElement]) -> None:
        """Create a closed path from Start, line/arc elements and Close."""
        super().__init__(PathBuilder._closed_path(elements))

    def copy(self) -> Self:
        """Create an independent authored contour, preserving scalar dependencies."""
        self._require_transform_scope()
        entity = Copy2DIR(self._current_entity())
        result = copy(self)
        if self._owner is not None:
            result._index = self._owner._append(entity)
        else:
            result._entity = entity
            register(result)
        return result

    def mirror(self, axis: Axis) -> Self:
        """Reflect across a local sketch axis through the origin.

        Args:
            axis: Axis.X reflects Y; Axis.Y reflects X.

        Returns:
            The same active sketch handle, or a new standalone value.
        """
        self._require_transform_scope()
        if axis not in (Axis.X, Axis.Y):
            raise _invalid("Contour mirror requires Axis.X or Axis.Y.")
        entity = Mirror2DIR(self._current_entity(), axis)
        if self._owner is not None:
            assert self._index is not None
            self._owner._replace_entity(self._index, entity)
            return self
        result = copy(self)
        result._entity = entity
        register(result, self)
        return result

    @property
    def vertices(self) -> NamedReferences[VertexReference]:
        """Return named theoretical profile vertices."""
        return vertices((self._current_entity(),))

    @property
    def segments(self) -> NamedReferences[SegmentReference]:
        """Return named authored profile segments."""
        return segments((self._current_entity(),))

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
    ) -> Shape3D:
        """Create a native sheet along the open chain."""
        owner = self._open_owner()
        require_owned(owner)
        sketch = owner.to_ir()
        rule = SheetRuleIR(
            rule_name,
            dimension_value(thickness),
            dimension_value(bend_radius),
            dimension_value(k_factor),
        )
        return create_solid(
            SheetContourFlangeIR(
                sketch, rule, dimension_value(distance), flip, reverse
            ),
            owner,
        )

    @classmethod
    def _from_open(
        cls, owner: Sketch, builder: PathBuilder, intent: PathIR
    ) -> Path2D:
        """Bind one finished open path to the exact original sketch index."""
        result = cls.__new__(cls)
        result._owner = owner
        result._index = owner._active_builder().finish_path(builder, intent)
        return result

    def _open_owner(self) -> Sketch:
        """Resolve the completed exact open path for solid operations."""
        owner = self._owner
        if owner is None:
            raise _scope_error("Expected a sketch-owned open path.")
        sketch = owner.to_ir()
        if sketch.open_path is None or sketch.open_path is not self.to_ir():
            raise _scope_error("Expected the exact completed chain.")
        return owner

    def _require_transform_scope(self) -> None:
        if active_sketch() is not self._owner:
            raise _scope_error("Transform a contour only in its owning Sketch.")
        if self._owner is None:
            require_owned(self)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
