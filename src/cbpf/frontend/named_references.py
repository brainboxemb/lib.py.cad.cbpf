"""Read-only collections of authored contour references."""

from collections.abc import Iterator, Mapping
from typing import TypeVar

from cbpf.ir.operations.profile import contour_definition, contour_reference_source
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import PathIR, Shape2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.contour_reference import (
    ProfileAddress,
    ProfileReference,
    SegmentReference,
    VertexReference,
)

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


def vertices(contours: tuple[Shape2DIR, ...]) -> NamedReferences[VertexReference]:
    """Collect vertex references from the original contour definitions."""
    return NamedReferences(
        tuple(
            VertexReference(owner, i, vertex.name)
            for owner, contour in _contours(contours)
            for i, vertex in enumerate(contour.vertices)
            if vertex.name is not None
        )
    )


def segments(contours: tuple[Shape2DIR, ...]) -> NamedReferences[SegmentReference]:
    """Collect segment references from the original contour definitions."""
    return NamedReferences(
        tuple(
            SegmentReference(owner, i, name)
            for owner, contour in _contours(contours)
            for i, name in enumerate(contour.segment_names())
        )
    )


def profile_address(
    shape: Shape3DIR, reference: ProfileReference | SegmentReference
) -> ProfileAddress:
    """Locate one original entity or named segment in the receiver history."""
    matches = []
    for history, node in enumerate(shape.operations.snapshots()):
        sketch = node.extrusion_sketch()
        if sketch is None:
            continue
        for index, entity in enumerate(sketch.entities):
            if isinstance(reference, ProfileReference):
                if entity is reference.source:
                    matches.append(ProfileAddress(history, index))
            elif contour_reference_source(entity) is reference.source:
                contour = contour_definition(entity)
                if (
                    contour is not None
                    and 0 <= reference.index < len(contour.segment_names())
                    and contour.segment_names()[reference.index] == reference.name
                ):
                    matches.append(ProfileAddress(history, index, reference.name))
    if len(matches) != 1:
        raise ForgeError(
            "INVALID_EDGE_SELECTION",
            "Expected one original profile in the receiver's history.",
            "model_definition",
        )
    return matches[0]


def _contours(
    contours: tuple[Shape2DIR, ...],
) -> Iterator[tuple[Shape2DIR, PathIR]]:
    for source in contours:
        owner = contour_reference_source(source)
        definition = contour_definition(owner)
        if definition is None:
            raise ForgeError(
                "INVALID_CONTOUR", "Expected a closed contour.", "model_definition"
            )
        yield owner, definition
