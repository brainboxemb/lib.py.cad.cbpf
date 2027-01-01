"""Common adapter plan for features using ordered closed sketch sections."""

from abc import ABC, abstractmethod

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.ir.sketch import SketchIR


class SectionFeaturePlan(ABC):
    """Retain original section dependencies and bind observed sketch identities."""

    def guide(self) -> SketchIR | None:
        """Return a separate open guide when the operation needs one."""
        return None

    @abstractmethod
    def sketch_dependencies(self) -> tuple[SketchIR, ...]:
        """Return the exact ordered closed sketch sections."""
        ...

    def named_source_index(self) -> int | None:
        """Identify a section supplying named source topology, when qualified."""
        return None

    @abstractmethod
    def command_for(self, operation: str, name: str | None) -> Command:
        """Prepare the native feature command for its material operation."""
        ...

    @abstractmethod
    def validate_command(self, command: Command) -> None:
        """Reject a mismatched command before creating any native section."""
        ...

    @abstractmethod
    def bind_sketches(self, command: Command, identities: tuple[int, ...]) -> Command:
        """Bind the observed section identities to the exact native command."""
        ...
