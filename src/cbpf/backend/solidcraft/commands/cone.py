"""Native SolidCraft cone command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import PrimitiveCommand


@dataclass(frozen=True)
class ConeCommand(PrimitiveCommand):
    """Create or combine a native cone using millimeter coordinates."""

    primitive_name = "cone"

    diameter: float | str
    height: float | str
    top_diameter: float | str
    base: tuple[float | str, float | str, float | str]
    axis: str | tuple[float, float, float]
    body_name: str | None
    operation: str = "new"

    def geometry_parameters(self) -> dict[str, object]:
        """Return the authored cone geometry fields."""
        return {
            "diameter": self.diameter,
            "height": self.height,
            "top_diameter": self.top_diameter,
            "base": list(self.base),
            "axis": self.axis if isinstance(self.axis, str) else list(self.axis),
        }
