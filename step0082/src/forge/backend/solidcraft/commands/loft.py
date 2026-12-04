"""Native solid loft with two observed section identities."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class LoftCommand(Command):
    """Connect ordered native profiles using one material feature."""

    operation: str = "new"
    body_name: str | None = None
    target: str | None = None
    sections: tuple[int, int] | None = None

    def bind(self, target: str | None, tool: str | None) -> "LoftCommand":
        """Bind exactly one live receiver for an applied join or cut."""
        if tool is not None or (self.operation == "new") != (target is None):
            raise ValueError("Invalid native loft target.")
        return replace(self, target=target)

    def bind_sections(self, identities: tuple[int, int]) -> "LoftCommand":
        """Bind distinct completed sketch identities in authored order."""
        if identities[0] == identities[1]:
            raise ValueError("Loft requires distinct native sections.")
        return replace(self, sections=identities)

    def to_dict(self) -> dict[str, object]:
        """Emit one native loft, not sampled extrusions."""
        if self.sections is None:
            raise ValueError("Native loft sections have not been bound.")
        params: dict[str, object] = {
            "sections": [{"sketch": section} for section in self.sections],
            "operation": self.operation,
        }
        if self.target is not None:
            params["targets"] = [self.target]
        if self.body_name is not None:
            params["body_name"] = self.body_name
        return {"command": "solid.loft", "params": params}
