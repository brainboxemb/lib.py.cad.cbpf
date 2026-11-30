"""Common contract for native SolidCraft command objects."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, replace


class Command(ABC):
    """A native CAD operation, independent of transport and execution state."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool arguments."""

    def bind(self, target: str | None, tool: str | None) -> Command:
        """Bind observed body identities, if supported by this command."""
        if target is not None or tool is not None:
            raise ValueError("This command does not accept body dependencies.")
        return self


@dataclass(frozen=True)
class BodyCommand(Command):
    """A dataclass command with a body_name input supplied by its subclass."""

    def bind(self, target: str | None, tool: str | None) -> Command:
        """Replace the target using the observed name; never predict it."""
        if tool is not None:
            raise ValueError("A single-body command cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self
