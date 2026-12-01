"""Native component ownership and activation commands."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class CreateComponentCommand(Command):
    """Create one named component at root and activate it."""

    name: str

    def to_dict(self) -> dict[str, object]:
        """Return the native creation request."""
        return {
            "command": "component.create",
            "params": {"name": self.name, "parent": 0, "activate": True},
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
