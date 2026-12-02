"""Common authored contour name inspection and allocation."""

from collections.abc import Sequence

from forge.frontend.named_references import (
    NamedReferences,
    SegmentReference,
    VertexReference,
    segments,
    vertices,
)
from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import ContourIR, ProfileMoveIR
from forge.shared.diagnostics import ForgeError


class Contour2D(Shape2D):
    """Closed contour with backend-independent semantic names."""

    @property
    def vertices(self) -> NamedReferences[VertexReference]:
        """Return named theoretical profile vertices."""
        return vertices((self._contour(),))

    @property
    def segments(self) -> NamedReferences[SegmentReference]:
        """Return named authored profile segments."""
        return segments((self._contour(),))

    def segment_names(self) -> tuple[str, ...]:
        """Return authored segment names in boundary order."""
        return self._contour().segment_names()

    def vertex_names(self) -> tuple[str, ...]:
        """Return theoretical vertex names in authoring order."""
        return tuple(v.name for v in self._contour().vertices)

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


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
