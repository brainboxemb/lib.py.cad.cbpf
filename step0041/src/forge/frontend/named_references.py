"""Read-only collections of authored contour references."""

from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from typing import TypeVar

from forge.ir.sketch import ContourIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True, eq=False)
class VertexReference:
    """A named theoretical vertex, not a native B-rep vertex."""

    source: ContourIR
    index: int

    @property
    def name(self) -> str:
        """Return the authored name."""
        return self.source.vertices[self.index].name


@dataclass(frozen=True, eq=False)
class SegmentReference:
    """A named authored contour segment, not a native edge."""

    source: ContourIR
    index: int

    @property
    def name(self) -> str:
        """Return the authored name."""
        return self.source.segments[self.index].name


T = TypeVar("T", VertexReference, SegmentReference)


class NamedReferences(Mapping[str, T]):
    """An ordered, read-only mapping of semantic references."""

    def __init__(self, references: tuple[T, ...]) -> None:
        """Index references without accepting ambiguous names."""
        self._references = {reference.name: reference for reference in references}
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
        tuple(VertexReference(c, i) for c in contours for i in range(len(c.vertices)))
    )


def segments(contours: tuple[ContourIR, ...]) -> NamedReferences[SegmentReference]:
    """Collect segment references in contour order."""
    return NamedReferences(
        tuple(SegmentReference(c, i) for c in contours for i in range(len(c.segments)))
    )
