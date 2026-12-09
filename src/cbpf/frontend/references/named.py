"""Read-only collections of authored contour references."""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from dataclasses import replace
from fnmatch import fnmatchcase
from typing import TYPE_CHECKING, TypeVar

from cbpf.ir.sketch import ContourIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.contour_reference import SegmentReference, VertexReference
from cbpf.shared.geometry.edges import Edges

if TYPE_CHECKING:
    from cbpf.frontend.bodies.shape import Shape

T = TypeVar("T", VertexReference, SegmentReference)


class NamedReferences(Mapping[str, T]):
    """An ordered, read-only mapping of semantic references."""

    def __init__(self, references: tuple[T, ...]) -> None:
        """Index references without accepting ambiguous names."""
        self._references: dict[str, T] = {
            reference.name: reference for reference in references
        }
        if len(self._references) != len(references):
            raise ForgeError(
                "AMBIGUOUS_CONTOUR_NAME",
                "Multiple source contours use the same name.",
                "model_definition",
            )

    @property
    def names(self) -> tuple[str, ...]:
        """Return names in authored order."""
        return tuple(self._references)

    def __getitem__(self, key: str) -> T:
        """Resolve one authored name."""
        return self._references[key]

    def __iter__(self) -> Iterator[str]:
        """Iterate names in authored order."""
        return iter(self._references)

    def __len__(self) -> int:
        """Return the number of named references."""
        return len(self._references)


def vertices(contours: tuple[ContourIR, ...]) -> NamedReferences[VertexReference]:
    """Collect vertex references in contour order."""
    return NamedReferences(
        tuple(
            VertexReference(c, i, vertex.name)
            for c in contours
            for i, vertex in enumerate(c.vertices)
        )
    )


def segments(contours: tuple[ContourIR, ...]) -> NamedReferences[SegmentReference]:
    """Collect segment references in contour order."""
    return NamedReferences(
        tuple(
            SegmentReference(c, i, name)
            for c in contours
            for i, name in enumerate(c.segment_names())
        )
    )


def normalize_edges(owner: Shape, selection: Edges) -> Edges:
    """Resolve authored names and ownership independently for each member."""
    if selection.kind == "union":
        return replace(
            selection,
            members=tuple(
                normalize_edges(owner, member) for member in selection.members
            ),
        )
    if selection.kind in ("vertices", "profile"):
        collection = (
            owner.vertices if selection.kind == "vertices" else owner.segments
        )
        names: list[str] = []
        for item in selection.names:
            if isinstance(item, str):
                if item in collection:
                    matches = [item]
                else:
                    matches = [
                        name for name in collection if fnmatchcase(name, item)
                    ]
            else:
                actual = collection.get(item.name)
                matches = (
                    [item.name]
                    if actual is not None
                    and actual.source is item.source
                    and actual.index == item.index
                    else []
                )
            if not matches:
                raise ForgeError(
                    "INVALID_EDGE_SELECTION",
                    "Unknown named edge or reference from another contour.",
                    "model_definition",
                )
            names.extend(name for name in matches if name not in names)
        selection = replace(selection, names=tuple(names))
    return selection
