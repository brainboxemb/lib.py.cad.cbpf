"""Native SolidCraft box creation command."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import BodyCommand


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

    length: float
    width: float
    height: float
    corner: tuple[float, float, float]
    body_name: str | None
    operation: str = "new"

    def to_dict(self) -> dict[str, object]:
        """Return the native solid.box command and its parameters."""
        if not self.body_name:
            raise ValueError("Native box target has not been bound.")
        params: dict[str, object] = {
            "length": self.length,
            "width": self.width,
            "height": self.height,
            "corner": list(self.corner),
            "operation": self.operation,
        }
        if self.operation == "new":
            params["body_name"] = self.body_name
        elif self.operation in {"join", "cut", "intersect"}:
            params["targets"] = [self.body_name]
        else:
            raise ValueError(f"Unsupported box operation: {self.operation}")
        return {"command": "solid.box", "params": params}
