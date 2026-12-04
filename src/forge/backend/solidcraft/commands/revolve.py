"""Exact native revolution command with observed sketch and receiver."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class RevolveCommand(Command):
    """Turn one native profile without constructing an independent Boolean tool."""

    origin: tuple[float | str, ...]
    direction: tuple[float, float, float]
    angle: float | str
    sym: bool
    operation: str = "new"
    body_name: str | None = None
    target: str | None = None
    sketch: int | None = None

    def bind(self, target: str | None, tool: str | None) -> "RevolveCommand":
        """Bind exactly one live receiver for an applied join or cut."""
        if tool is not None or (self.operation == "new") != (target is None):
            raise ValueError("Invalid native revolve target.")
        return replace(self, target=target)

    def bind_sketch(self, identity: int) -> "RevolveCommand":
        """Bind the one completed sketch with one observed region."""
        return replace(self, sketch=identity)

    def to_dict(self) -> dict[str, object]:
        """Serialize the exact axis, extent and observed identities."""
        if self.sketch is None:
            raise ValueError("Native revolve sketch has not been bound.")
        params: dict[str, object] = {
            "sketch": self.sketch,
            "axis": {"origin": list(self.origin), "dir": list(self.direction)},
            "angle": self.angle,
            "operation": self.operation,
        }
        if self.sym:
            params["direction"] = "symmetric"
        if self.target is not None:
            params["targets"] = [self.target]
        if self.body_name is not None:
            params["body_name"] = self.body_name
        return {"command": "solid.revolve", "params": params}
