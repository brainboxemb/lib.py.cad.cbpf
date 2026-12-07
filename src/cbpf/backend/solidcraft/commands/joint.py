"""Typed native joint commands using observed occurrence identities."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.shared.geometry.frame import Frame


@dataclass(frozen=True)
class GroundOccurrenceCommand(Command):
    """Set explicit grounding for one physical occurrence."""

    path: tuple[int, ...]
    grounded: bool

    def to_dict(self) -> dict[str, object]:
        """Emit an exact occurrence/path reference."""
        return {
            "command": "occurrence.ground",
            "params": {
                "occurrence": self.path[-1],
                "path": list(self.path),
                "grounded": self.grounded,
            },
        }


@dataclass(frozen=True)
class RevoluteJointCommand(Command):
    """Native revolute relationship using resolved world frames."""

    parent_path: tuple[int, ...]
    child_path: tuple[int, ...]
    parent_frame: Frame
    child_frame: Frame
    name: str
    value: float
    limits: tuple[float, float] | None
    flip: bool

    def to_dict(self) -> dict[str, object]:
        """Retain the native joint's clocking, initial angle and limits."""
        params: dict[str, object] = {
            "type": "revolute",
            "name": self.name,
            "a": _origin(self.parent_path, self.parent_frame),
            "b": _origin(self.child_path, self.child_frame),
            "values": [self.value],
            "flip": self.flip,
            "angle": 0,
        }
        if self.limits is not None:
            params["limits"] = [list(self.limits)]
        return {"command": "joint.create", "params": params}


@dataclass(frozen=True)
class InspectJointCommand(Command):
    """Read the exact newly created native relationship."""

    joint: int

    def to_dict(self) -> dict[str, object]:
        """Request the native inspection by observed identity."""
        return {"command": "joint.inspect", "params": {"joint": self.joint}}


def _origin(path: tuple[int, ...], frame: Frame) -> dict[str, object]:
    return {
        "occurrence": path[-1],
        "path": list(path),
        "point": list(frame.point),
        "z": list(frame.z),
        "x": list(frame.x),
    }
