"""Native component ownership and activation commands."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import Command
from forge.ir.pose import Matrix4


@dataclass(frozen=True)
class CreateComponentCommand(Command):
    """Create one named component at root and activate it."""

    name: str
    parent: int = 0
    grounded: bool | None = None

    def to_dict(self) -> dict[str, object]:
        """Return the native creation request."""
        params: dict[str, object] = {
            "name": self.name,
            "parent": self.parent,
            "activate": True,
        }
        if self.grounded is not None:
            params["grounded"] = self.grounded
        return {"command": "component.create", "params": params}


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
    translation: tuple[float | str, float | str, float | str] | None = None

    def to_dict(self) -> dict[str, object]:
        """Return a row-major native absolute placement request."""
        params: dict[str, object] = {
            "occurrence": self.occurrence,
            "capture": True,
            "move_grounded": True,
        }
        if self.translation is None:
            params["to_matrix"] = [list(row) for row in self.matrix]
        else:
            params["matrix"] = [
                [*self.matrix[i][:3], value] for i, value in enumerate(self.translation)
            ] + [[0, 0, 0, 1]]
            params["space"] = "local"
        return {"command": "occurrence.move", "params": params}
