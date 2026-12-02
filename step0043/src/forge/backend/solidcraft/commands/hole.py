"""Native hole command with receiver binding at execution."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class HoleCommand(Command):
    """Drill one native body from an authored entry point."""

    position: tuple[float | str, float | str, float | str]
    direction: XYZ
    diameter: float | str | None
    depth: float | str | None = None
    body: str | None = None
    options: tuple[tuple[str, object], ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "HoleCommand":
        """Bind the one live receiver; no independent tool body exists."""
        if target is None or tool is not None:
            raise ValueError("Expected one target body.")
        return replace(self, body=target)

    def to_dict(self) -> dict[str, object]:
        """Omit depth for native through-all drilling."""
        if self.body is None:
            raise ValueError("Missing target body.")
        params: dict[str, object] = {
            "position": list(self.position),
            "direction": list(self.direction),
            "targets": [self.body],
        }
        if self.diameter is not None:
            params["diameter"] = self.diameter
        params.update(self.options)
        if self.depth is not None:
            params["depth"] = self.depth
        return {"command": "solid.hole", "params": params}
