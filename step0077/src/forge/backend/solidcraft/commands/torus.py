"""Native SolidCraft torus command."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import BodyCommand


@dataclass(frozen=True)
class TorusCommand(BodyCommand):
    """Create or combine a native torus using millimeter coordinates."""

    major: float | str
    minor: float | str
    center: tuple[float | str, float | str, float | str]
    body_name: str | None
    operation: str = "new"

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed target while preserving this command's fields."""
        if tool is not None:
            raise ValueError("A single-body command cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return the native command with an explicit target or new body name."""
        if not self.body_name:
            raise ValueError("Native torus target has not been bound.")
        params: dict[str, object] = {
            "major": self.major,
            "minor": self.minor,
            "center": list(self.center),
            "operation": self.operation,
        }
        if self.operation == "new":
            params["body_name"] = self.body_name
        elif self.operation in {"join", "cut", "intersect"}:
            params["targets"] = [self.body_name]
        else:
            raise ValueError(f"Unsupported torus operation: {self.operation}")
        return {"command": "solid.torus", "params": params}
