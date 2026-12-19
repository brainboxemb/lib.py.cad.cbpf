"""Native independent body copy and rename commands."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand


@dataclass(frozen=True)
class CopyBodyCommand(BodyCommand):
    """Copy one existing native body without modifying its source."""

    preserves_target_result = True

    name: str | None = None
    body_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the source identity, not its authored label."""
        if tool is not None:
            raise ValueError("A copy cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Emit the native zero-displacement copy operation."""
        if not self.body_name:
            raise ValueError("Native copy source has not been bound.")
        params: dict[str, object] = {
            "bodies": [self.body_name],
            "copy": True,
            "translate": [0, 0, 0],
        }
        if self.name is not None:
            params["body_name"] = self.name
        return {"command": "solid.move", "params": params}


@dataclass(frozen=True)
class RenameBodyCommand(BodyCommand):
    """Rename exactly one observed native body."""

    name: str
    body_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed source identity."""
        if tool is not None:
            raise ValueError("A rename cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Emit body.rename rather than a geometry feature."""
        if not self.body_name:
            raise ValueError("Native rename source has not been bound.")
        return {
            "command": "body.rename",
            "params": {"body": self.body_name, "name": self.name},
        }
