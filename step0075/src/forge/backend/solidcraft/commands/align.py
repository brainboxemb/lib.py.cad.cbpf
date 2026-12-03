"""Native associative body alignment using observed exact face names."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class AlignCommand(Command):
    """Align one body to an independently retained support body."""

    body: str | None = None
    from_face: str | None = None
    support: str | None = None
    to_face: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "AlignCommand":
        """Bind the moving body, without consuming a support."""
        if target is None or tool is not None:
            raise ValueError("Expected one moving body.")
        return replace(self, body=target)

    def bind_frames(self, from_face: str, support: str, to_face: str) -> "AlignCommand":
        """Bind actual observed native face identities."""
        if not from_face or not support or not to_face or support == self.body:
            raise ValueError("Expected two distinct bodies and exact face names.")
        return replace(self, from_face=from_face, support=support, to_face=to_face)

    def to_dict(self) -> dict[str, object]:
        """Emit native re-resolved frame objects, not raw joint-origin names."""
        if not all((self.body, self.from_face, self.support, self.to_face)):
            raise ValueError("Missing native alignment frames.")
        return {
            "command": "solid.align",
            "params": {
                "bodies": [self.body],
                "from_frame": {"face": self.from_face, "body": self.body},
                "to_frame": {"face": self.to_face, "body": self.support},
            },
        }
