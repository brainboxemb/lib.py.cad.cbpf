"""Managed material scale command for SolidCraft."""

from dataclasses import dataclass, replace
from typing import Literal

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.ir.operations.history import MaterialUse
from cbpf.shared.geometry.frame import XYZ

WireScalar = float | str


@dataclass(frozen=True)
class ScaleCommand(BodyCommand):
    """Scale one observed body about a fixed or associated point."""

    material_use = MaterialUse.SCALE

    factor: WireScalar | tuple[WireScalar, WireScalar, WireScalar]
    origin: XYZ | None
    identity: bool
    body_name: str | None = None
    about: Literal["centre", "vertex"] | None = None
    vertex_edges: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind exactly one live material receiver."""
        if target is None or tool is not None:
            raise ValueError("Scale requires one source body.")
        return replace(self, body_name=target)

    def to_dict(self) -> dict[str, object]:
        """Emit one managed scale with uniform or per-axis factor expressions."""
        if not self.body_name:
            raise ValueError("Scale source must be bound.")
        params: dict[str, object] = {"bodies": [self.body_name]}
        if self.about == "centre" and self.origin is None and not self.vertex_edges:
            params["about"] = "centre"
        elif (
            self.about == "vertex"
            and self.origin is not None
            and len(self.vertex_edges) == len(set(self.vertex_edges)) == 3
        ):
            params["about"] = {
                "type": "vertex",
                "at": list(self.origin),
                "edges": list(self.vertex_edges),
            }
        elif self.about is None and self.origin is not None and not self.vertex_edges:
            params["origin"] = list(self.origin)
        else:
            raise ValueError("Scale requires a complete point selection.")
        if isinstance(self.factor, tuple):
            params["factors"] = list(self.factor)
        else:
            params["factor"] = self.factor
        return {"command": "solid.scale", "params": params}
