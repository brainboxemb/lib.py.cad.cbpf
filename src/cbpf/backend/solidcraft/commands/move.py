"""Native translation of a realized SolidCraft body."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.ir.operations.history import MaterialUse


@dataclass(frozen=True)
class MoveCommand(BodyCommand):
    """Translate a body identified by the preceding observed result."""

    material_use = MaterialUse.MOVE

    offset: tuple[float | str, float | str, float | str]
    body_name: str | None
    retained_split: bool = False

    def to_dict(self) -> dict[str, object]:
        """Return the native Move feature with an explicitly bound body."""
        if not self.body_name:
            raise ValueError("Native move target has not been bound.")
        return {
            "command": "solid.move",
            "params": {"bodies": [self.body_name], "translate": list(self.offset)},
        }
