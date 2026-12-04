"""Native shell command with observed exact face names."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command
from forge.ir.shape import Face


@dataclass(frozen=True)
class ShellCommand(Command):
    """Inward wall thickness and explicitly selected openings."""

    thickness: float | str
    openings: tuple[Face, ...]
    body: str | None = None
    faces: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "ShellCommand":
        """Bind the one observed receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one shell target.")
        return replace(self, body=target)

    def bind_faces(self, faces: tuple[str, ...]) -> "ShellCommand":
        """Bind exact distinct native face identities."""
        if len(faces) != len(self.openings) or len(set(faces)) != len(faces):
            raise ValueError("Expected distinct exact shell faces.")
        return replace(self, faces=faces)

    def to_dict(self) -> dict[str, object]:
        """Serialize one native shell, never a synthetic inner body."""
        if self.body is None or not self.faces:
            raise ValueError("Missing shell body or face bindings.")
        return {
            "command": "solid.shell",
            "params": {
                "body": self.body,
                "faces": list(self.faces),
                "thickness": self.thickness,
                "direction": "inside",
                "tangent_chain": False,
            },
        }
