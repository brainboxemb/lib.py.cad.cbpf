"""Native translation of a realized SolidCraft body."""

from dataclasses import dataclass

from forge.backend.solidcraft.commands.command import BodyCommand


@dataclass(frozen=True)
class MoveCommand(BodyCommand):
    """Translate a body identified by the preceding observed result."""

    offset: tuple[float, float, float]
    body_name: str | None

    def to_dict(self) -> dict[str, object]:
        """Return the native Move feature with an explicitly bound body."""
        if not self.body_name:
            raise ValueError("Native move target has not been bound.")
        return {
            "command": "solid.move",
            "params": {"bodies": [self.body_name], "translate": list(self.offset)},
        }
