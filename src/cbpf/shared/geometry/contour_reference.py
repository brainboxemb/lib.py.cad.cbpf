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


@dataclass(frozen=True, eq=False)
class ProfileReference:
    """Identify one exact authored sketch entity."""

    source: object


@dataclass(frozen=True)
class ProfileAddress:
    """Identify one profile or segment in the receiver's authored history."""

    history: int
    entity: int
    segment: str | None = None

    def to_dict(self) -> dict[str, object]:
        """Serialize the address without a backend topology identity."""
        return {"history": self.history, "entity": self.entity, "segment": self.segment}
