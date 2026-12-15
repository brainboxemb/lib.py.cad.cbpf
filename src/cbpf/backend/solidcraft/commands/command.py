"""Common contract for native SolidCraft command objects."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import ClassVar

from cbpf.ir.operations.history import MaterialUse


class Command(ABC):
    """A native CAD operation, independent of transport and execution state."""

    material_use: ClassVar[MaterialUse] = MaterialUse.OTHER

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool arguments."""

    def bind(self, target: str | None, tool: str | None) -> Command:
        """Bind observed body identities, if supported by this command."""
        if target is not None or tool is not None:
            raise ValueError("This command does not accept body dependencies.")
        return self


class BodyCommand(Command):
    """A dataclass command with a body_name input supplied by its subclass."""

    @abstractmethod
    def bind(self, target: str | None, tool: str | None) -> Command:
        """Bind the observed name to the concrete body's typed command."""
