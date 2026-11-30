"""Native commands for authoring one sketch."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class SketchCreateCommand(Command):
    """Start an explicitly named sketch."""

    name: str
    plane: str

    def to_dict(self) -> dict[str, object]:
        """Return the native sketch creation request."""
        return {"command": "sketch.create", "params": {"name": self.name, "plane": self.plane}}


@dataclass(frozen=True)
class SketchRectangleCommand(Command):
    """Draw a centered rectangle in the active sketch."""

    center: tuple[float, float]
    corner: tuple[float, float]

    def to_dict(self) -> dict[str, object]:
        """Return native rectangle coordinates."""
        return {
            "command": "sketch.rectangle.center",
            "params": {"center": list(self.center), "corner": list(self.corner)},
        }


@dataclass(frozen=True)
class SketchCircleCommand(Command):
    """Draw a circle in the active sketch."""

    center: tuple[float, float]
    diameter: float

    def to_dict(self) -> dict[str, object]:
        """Return native circle geometry."""
        return {
            "command": "sketch.circle.center",
            "params": {"center": list(self.center), "diameter": self.diameter},
        }


@dataclass(frozen=True)
class SketchFinishCommand(Command):
    """Finish the active sketch without making a solid."""

    def to_dict(self) -> dict[str, object]:
        """Return the native finish request."""
        return {"command": "sketch.finish", "params": {}}
