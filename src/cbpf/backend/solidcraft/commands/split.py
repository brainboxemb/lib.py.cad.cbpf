"""Managed material partition command for SolidCraft."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand, ResultRole
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.shared.geometry import Keep, Plane
from cbpf.shared.geometry.plane import standard_frame


@dataclass(frozen=True)
class SplitCommand(BodyCommand):
    """Split one observed body by an owner-local plane."""

    plane: Plane | ConstructionPlaneIR | int
    body_name: str | None = None
    keep: Keep = Keep.BOTH
    role_outputs: bool = False

    @property
    def result_role(self) -> ResultRole:
        """Return the planned material result."""
        return "terminal_split"

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind exactly one live source and no tool."""
        if target is None or tool is not None:
            raise ValueError("Split requires one source body.")
        return replace(self, body_name=target)

    def to_dict(self) -> dict[str, object]:
        """Retain a construction-plane feature reference or standard plane."""
        if not self.body_name or isinstance(self.plane, ConstructionPlaneIR):
            raise ValueError("Split source and plane must be bound.")
        plane: object = self.plane
        if isinstance(self.plane, Plane):
            plane = {
                "normal": list(standard_frame(self.plane).z),
                "origin": [0, 0, 0],
            }
        return {
            "command": "solid.split_body",
            "params": {"body": self.body_name, "plane": plane},
        }
