"""Native body reflection and timeline removal commands."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.shared.geometry import Plane


@dataclass(frozen=True)
class MirrorCommand(BodyCommand):
    """Reflect one observed body without combining it with the original."""

    plane: Plane | ConstructionPlaneIR | int
    body_name: str | None = None
    result_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the source body identity."""
        if tool is not None:
            raise ValueError("A mirror cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return a native independent body mirror operation."""
        if not self.body_name:
            raise ValueError("Native mirror source has not been bound.")
        if isinstance(self.plane, ConstructionPlaneIR):
            raise ValueError("Native construction plane has not been bound.")
        params: dict[str, object] = {
            "bodies": [self.body_name],
            "plane": self.plane.value if isinstance(self.plane, Plane) else self.plane,
            "combine": False,
        }
        if self.result_name is not None:
            params["body_name"] = self.result_name
        return {"command": "solid.mirror", "params": params}


@dataclass(frozen=True)
class RemoveCommand(BodyCommand):
    """Remove a body from the timeline without deleting its history."""

    body_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the source body to remove."""
        if tool is not None:
            raise ValueError("A remove cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return the native timeline removal operation."""
        if not self.body_name:
            raise ValueError("Native removal source has not been bound.")
        return {
            "command": "solid.remove",
            "params": {"bodies": [self.body_name]},
        }
