"""Common authored contour name inspection and allocation."""

from collections.abc import Sequence
from copy import copy
from dataclasses import replace
from typing import Self

from forge.frontend.authoring import register, require_owned

from forge.frontend.named_references import (
    NamedReferences,
    SegmentReference,
    VertexReference,
    segments,
    vertices,
)
from forge.frontend.primitives2d.shape import Shape2D
from forge.frontend.sketch import _scope_error, active_sketch
from forge.ir.scalar import ScalarIR, scale_scalar
from forge.ir.sketch import ArcThroughSegmentIR, ContourIR, ProfileIR, ProfileMoveIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.axis import Axis


class Contour2D(Shape2D):
    """Closed contour with backend-independent semantic names."""

    def copy(self) -> Self:
        """Create an independent authored contour, preserving scalar dependencies."""
        self._require_transform_scope()
        result = copy(self)
        result._entity = _reflect(self._entity, 1, 1)
        if self._owner is not None:
            assert isinstance(result._entity, ContourIR)
            result._index = self._owner._append(result._entity)
        else:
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
        entity = _reflect(
            self._entity, -1 if axis is Axis.Y else 1, -1 if axis is Axis.X else 1
        )
        if self._owner is not None:
            assert self._index is not None and isinstance(entity, ContourIR)
            self._owner._replace_entity(self._index, entity)
            self._entity = entity
            return self
        result = copy(self)
        result._entity = entity
        register(result, self)
        return result

    @property
    def vertices(self) -> NamedReferences[VertexReference]:
        """Return named theoretical profile vertices."""
        return vertices((self._contour(),))

    @property
    def segments(self) -> NamedReferences[SegmentReference]:
        """Return named authored profile segments."""
        return segments((self._contour(),))

    def _require_transform_scope(self) -> None:
        if active_sketch() is not self._owner:
            raise _scope_error("Transform a contour only in its owning Sketch.")
        if self._owner is None:
            require_owned(self)

    def _contour(self) -> ContourIR:
        entity = self._entity
        while isinstance(entity, ProfileMoveIR):
            entity = entity.source
        assert isinstance(entity, ContourIR)
        return entity


def allocate_names(
    kinds: Sequence[str], explicit: Sequence[str | None]
) -> tuple[str, ...]:
    """Allocate deterministic names, reserving explicit names in advance."""
    if len(kinds) != len(explicit):
        raise _invalid("Expected a naming kind per element.")
    supplied = [name for name in explicit if name is not None]
    if any(not isinstance(name, str) or not name.strip() for name in supplied):
        raise _invalid("Expected nonempty names.")
    if len(set(supplied)) != len(supplied):
        raise _invalid("Duplicate contour name.")
    used = set(supplied)
    result: list[str] = []
    counts: dict[str, int] = {}
    for prefix, name in zip(kinds, explicit, strict=True):
        index = counts.get(prefix, 0) + 1
        counts[prefix] = index
        if name is None:
            candidate = f"{prefix}{index}"
            while candidate in used:
                index += 1
                candidate = f"{prefix}{index}"
            name = candidate
            used.add(name)
        result.append(name)
    return tuple(result)


def _reflect(entity: ProfileIR, sx: int, sy: int) -> ProfileIR:
    """Clone a contour and reflect coordinates without evaluating expressions."""

    def point(
        value: tuple[float | ScalarIR, float | ScalarIR],
    ) -> tuple[float | ScalarIR, float | ScalarIR]:
        return scale_scalar(value[0], sx), scale_scalar(value[1], sy)

    if isinstance(entity, ProfileMoveIR):
        return replace(
            entity, source=_reflect(entity.source, sx, sy), offset=point(entity.offset)
        )
    assert isinstance(entity, ContourIR)
    return replace(
        entity,
        vertices=tuple(replace(v, point=point(v.point)) for v in entity.vertices),
        segments=tuple(
            replace(s, through=point(s.through))
            if isinstance(s, ArcThroughSegmentIR)
            else s
            for s in entity.segments
        ),
        position=point(entity.position),
    )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
