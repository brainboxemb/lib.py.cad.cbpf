"""Managed material scale command for SolidCraft."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.shared.geometry.frame import XYZ

WireScalar = float | str


@dataclass(frozen=True)
class ScaleCommand(BodyCommand):
    """Scale one observed body about an owner-local fixed point."""

    factor: WireScalar | tuple[WireScalar, WireScalar, WireScalar]
    origin: XYZ
    identity: bool
    body_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind exactly one live material receiver."""
        if target is None or tool is not None:
            raise ValueError("Scale requires one source body.")
        return replace(self, body_name=target)

    def to_dict(self) -> dict[str, object]:
        """Emit one managed scale with uniform or per-axis factor expressions."""
        if not self.body_name:
            raise ValueError("Scale source must be bound.")
        params: dict[str, object] = {
            "bodies": [self.body_name],
            "origin": list(self.origin),
        }
        if isinstance(self.factor, tuple):
            params["factors"] = list(self.factor)
        else:
            params["factor"] = self.factor
        return {"command": "solid.scale", "params": params}
