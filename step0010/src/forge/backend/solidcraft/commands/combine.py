"""Native operation on two already realized body identities."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class CombineCommand(Command):
    """Combine the target and tool; consume the temporary tool body."""

    operation: str
    target: str | None = None
    tool: str | None = None

    def to_dict(self) -> dict[str, object]:
        """Return the native solid.combine command."""
        if not self.target or not self.tool or self.target == self.tool:
            raise ValueError("Combine requires distinct observed identities.")
        if self.operation not in {"join", "cut", "intersect"}:
            raise ValueError(f"Unsupported combine operation: {self.operation}")
        return {
            "command": "solid.combine",
            "params": {
                "operation": self.operation,
                "target": self.target,
                "tools": [self.tool],
                "keep_tools": False,
            },
        }
