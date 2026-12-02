"""Typed, backend-independent authored contour references."""

from dataclasses import dataclass


@dataclass(frozen=True, eq=False)
class VertexReference:
    """Reference one theoretical vertex by its exact authored source."""

    source: object
    index: int
    name: str


@dataclass(frozen=True, eq=False)
class SegmentReference:
    """Reference one segment by its exact authored source."""

    source: object
    index: int
    name: str
