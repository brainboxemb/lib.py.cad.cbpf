"""Native operation on two already realized body identities."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command, ResultRole


@dataclass(frozen=True)
class CombineCommand(Command):
    """Combine the target and tool; consume the temporary tool body."""

    operation: str
    target: str | None = None
    tool: str | None = None

    @property
    def result_role(self) -> ResultRole:
        """Return the planned material result."""
        return "variable"

    def bind(self, target: str | None, tool: str | None) -> Command:
        """Bind both observed operands of the Boolean operation."""
        if target is None or tool is None:
            raise ValueError("Combine requires two body dependencies.")
        return replace(self, target=target, tool=tool)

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
