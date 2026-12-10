"""Native SolidCraft box creation command."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand


@dataclass(frozen=True)
class BoxCommand(BodyCommand):
    """Create a new SolidCraft box at its native corner position.

    Dimensions and corner coordinates use millimeters. Unlike BoxIR,
    this object represents a concrete SolidCraft operation.

    Attributes:
        length: Dimension along X.
        width: Dimension along Y.
        height: Dimension along Z.
        corner: Minimum XYZ coordinates in millimeters.
        body_name: Requested native body name.
    """

    length: float | str
    width: float | str
    height: float | str
    corner: tuple[float | str, float | str, float | str] | None
    body_name: str | None
    operation: str = "new"
    center: tuple[float | str, float | str, float | str] | None = None
    feature_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed target while preserving this command's fields."""
        if tool is not None:
            raise ValueError("A single-body command cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return the native solid.box command and its parameters."""
        if not self.body_name:
            raise ValueError("Native box target has not been bound.")
        params: dict[str, object] = {
            "length": self.length,
            "width": self.width,
            "height": self.height,
            "operation": self.operation,
        }
        if self.center is not None:
            params["center"] = list(self.center)
        elif self.corner is not None:
            params["corner"] = list(self.corner)
        else:
            raise ValueError("Native box position has not been specified.")
        if self.operation == "new":
            params["body_name"] = self.body_name
            if self.feature_name is not None:
                params["name"] = self.feature_name
        elif self.operation in {"join", "cut", "intersect"}:
            params["targets"] = [self.body_name]
        else:
            raise ValueError(f"Unsupported box operation: {self.operation}")
        return {"command": "solid.box", "params": params}
