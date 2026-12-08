"""Typed native construction-plane operations."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class ConstructionPlaneCommand(Command):
    """Create one exact plane from an explicit frame or observed parent plane."""

    name: str
    base: dict[str, object] | int | None
    origin: tuple[float | str, float | str, float | str]
    axis: tuple[int, int, int] | None = None
    angle: float | str = 0

    def to_dict(self) -> dict[str, object]:
        """Create a native plane at angle or retain the explicit base at zero offset."""
        if self.base is None:
            raise ValueError("Native parent plane has not been bound.")
        if self.axis is None:
            return {
                "command": "construct.plane.offset",
                "params": {"name": self.name, "base": self.base, "offset": 0},
            }
        return {
            "command": "construct.plane.at_angle",
            "params": {
                "name": self.name,
                "base": self.base,
                "axis": {"origin": list(self.origin), "dir": list(self.axis)},
                "angle": self.angle,
            },
        }
