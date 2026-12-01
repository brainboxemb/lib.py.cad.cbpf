"""Native rigid rotation of an observed SolidCraft body."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import BodyCommand
from forge.shared.geometry.rotation import Matrix4


@dataclass(frozen=True)
class RotateCommand(BodyCommand):
    """Rotate an existing body without creating a copy."""

    matrix: Matrix4
    body_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed body identity."""
        if tool is not None:
            raise ValueError("A rotation cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Emit one native Move feature with a row-major rigid matrix."""
        if not self.body_name:
            raise ValueError("Native rotation source has not been bound.")
        return {
            "command": "solid.move",
            "params": {
                "bodies": [self.body_name],
                "matrix": [list(row) for row in self.matrix],
            },
        }
