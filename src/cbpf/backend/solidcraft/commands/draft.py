"""SolidCraft Draft with explicit receiver, faces and neutral plane."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.shape import Face
from cbpf.shared.geometry import Plane
from cbpf.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class DraftCommand(Command):
    """Tilt the exact selected faces of one body."""

    angle: float | str
    selection: tuple[Face | str, ...]
    neutral_plane: Plane | ConstructionPlaneIR | int
    pull: XYZ | None = None
    body: str | None = None
    faces: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "DraftCommand":
        """Bind one observed receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one Draft target.")
        return replace(self, body=target)

    def bind_faces(self, faces: tuple[str, ...]) -> "DraftCommand":
        """Bind distinct observed face names."""
        if (
            not faces
            or len(faces) != len(self.selection)
            or len(set(faces)) != len(faces)
            or any(not name for name in faces)
        ):
            raise ValueError("Expected distinct exact Draft faces.")
        return replace(self, faces=faces)

    def to_dict(self) -> dict[str, object]:
        """Serialize Draft only after receiver, faces and plane are bound."""
        if self.body is None or not self.faces:
            raise ValueError("Missing Draft body or face bindings.")
        if isinstance(self.neutral_plane, ConstructionPlaneIR):
            raise ValueError("Missing Draft construction plane binding.")
        params: dict[str, object] = {
            "body": self.body,
            "faces": list(self.faces),
            "angle": self.angle,
            "neutral": (
                self.neutral_plane.value
                if isinstance(self.neutral_plane, Plane)
                else self.neutral_plane
            ),
        }
        if self.pull is not None:
            params["pull"] = list(self.pull)
        return {"command": "solid.draft", "params": params}
