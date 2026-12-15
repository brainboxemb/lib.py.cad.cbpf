"""Native rigid rotation of an observed SolidCraft body."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.ir.operations.history import MaterialUse
from cbpf.shared.geometry.rotation import Matrix4


@dataclass(frozen=True)
class RotateCommand(BodyCommand):
    """Rotate an existing body without creating a copy."""

    material_use = MaterialUse.ROTATE

    matrix: Matrix4 | None
    body_name: str | None = None
    axis: tuple[float, float, float] | None = None
    angle: float | str | None = None
    origin: tuple[float | str, float | str, float | str] | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed body identity."""
        if tool is not None:
            raise ValueError("A rotation cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Emit one native Move feature with a row-major rigid matrix."""
        if not self.body_name:
            raise ValueError("Native rotation source has not been bound.")
        params: dict[str, object] = {"bodies": [self.body_name]}
        if self.matrix is not None:
            params["matrix"] = [list(row) for row in self.matrix]
        else:
            if self.axis is None or self.angle is None or self.origin is None:
                raise ValueError(
                    "Axis-angle rotation requires a complete native pivot."
                )
            params.update(
                axis=list(self.axis), angle=self.angle, origin=list(self.origin)
            )
        return {"command": "solid.move", "params": params}
