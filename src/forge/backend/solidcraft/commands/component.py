"""Native component ownership and activation commands."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import Command
from forge.ir.pose import Matrix4


@dataclass(frozen=True)
class CreateComponentCommand(Command):
    """Create one named component at root and activate it."""

    name: str
    parent: int = 0

    def to_dict(self) -> dict[str, object]:
        """Return the native creation request."""
        return {
            "command": "component.create",
            "params": {"name": self.name, "parent": self.parent, "activate": True},
        }


@dataclass(frozen=True)
class ActivateComponentCommand(Command):
    """Activate a component by observed native ID."""

    component: int

    def to_dict(self) -> dict[str, object]:
        """Return the native activation request."""
        return {
            "command": "component.activate",
            "params": {"component": self.component},
        }


@dataclass(frozen=True)
class CopyOccurrenceCommand(Command):
    """Place an existing definition again at the source occurrence pose."""

    occurrence: int

    def to_dict(self) -> dict[str, object]:
        """Return a linked native occurrence copy request."""
        return {
            "command": "occurrence.copy",
            "params": {"occurrence": self.occurrence},
        }


@dataclass(frozen=True)
class PlaceOccurrenceCommand(Command):
    """Capture a proper rigid occurrence pose using its observed ID."""

    occurrence: int
    matrix: Matrix4

    def to_dict(self) -> dict[str, object]:
        """Return a row-major native absolute placement request."""
        return {
            "command": "occurrence.move",
            "params": {
                "occurrence": self.occurrence,
                "to_matrix": [list(row) for row in self.matrix],
                "capture": True,
                "move_grounded": True,
            },
        }
