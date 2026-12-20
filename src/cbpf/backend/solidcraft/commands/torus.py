"""Native SolidCraft torus command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import PrimitiveCommand


@dataclass(frozen=True)
class TorusCommand(PrimitiveCommand):
    """Create or combine a native torus using millimeter coordinates."""

    primitive_name = "torus"

    major: float | str
    minor: float | str
    center: tuple[float | str, float | str, float | str]
    body_name: str | None
    operation: str = "new"

    def geometry_parameters(self) -> dict[str, object]:
        """Return the authored torus geometry fields."""
        return {
            "major": self.major,
            "minor": self.minor,
            "center": list(self.center),
        }
