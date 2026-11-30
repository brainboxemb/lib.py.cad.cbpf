"""Common contract for native SolidCraft command objects."""

from abc import ABC, abstractmethod


class Command(ABC):
    """A native CAD operation, independent of transport and execution state."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool arguments."""
