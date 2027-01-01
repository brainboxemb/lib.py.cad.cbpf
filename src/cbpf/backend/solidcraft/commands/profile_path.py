"""Commands for guided solids and coils."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class ProfilePathCommand(Command):
    """Retain dimensions while binding observed references."""

    kind: str
    params: dict[str, object]

    def bind(self, target: str | None, tool: str | None) -> "ProfilePathCommand":
        """Bind only the explicit receiver of a join or cut."""
        if tool is not None or (self.params["operation"] == "new") != (target is None):
            raise ValueError("Invalid feature receiver.")
        return (
            self
            if target is None
            else replace(self, params={**self.params, "targets": [target]})
        )

    def bind_path(self, sketch: int, curves: tuple[str, ...]) -> "ProfilePathCommand":
        """Use the original ordered curve identities."""
        if not curves or len(set(curves)) != len(curves) or self.kind == "coil":
            raise ValueError("Invalid guide.")
        return replace(
            self, params={**self.params, "path_sketch": sketch, "path": list(curves)}
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize the completed command."""
        if self.kind != "coil" and "path" not in self.params:
            raise ValueError("Missing guide.")
        if (
            self.kind != "pipe"
            and "diameter" not in self.params
            and "sketch" not in self.params
        ):
            raise ValueError("Missing section.")
        return {"command": "solid." + self.kind, "params": dict(self.params)}
