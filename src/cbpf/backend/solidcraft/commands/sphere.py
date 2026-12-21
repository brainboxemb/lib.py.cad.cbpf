"""Native SolidCraft sphere command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import PrimitiveCommand


@dataclass(frozen=True)
class SphereCommand(PrimitiveCommand):
    """Create or combine a native sphere using millimeter coordinates."""

    primitive_name = "sphere"

    radius: float | str
    center: tuple[float | str, float | str, float | str]
    body_name: str | None
    operation: str = "new"

    def geometry_parameters(self) -> dict[str, object]:
        """Return the authored sphere geometry fields."""
        return {"radius": self.radius, "center": list(self.center)}
