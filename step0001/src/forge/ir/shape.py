"""Backend-neutral geometry contract."""

from abc import ABC, abstractmethod


class ShapeIR(ABC):
    """A typed geometry value with an inspection representation."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return JSON-compatible geometry intent."""
