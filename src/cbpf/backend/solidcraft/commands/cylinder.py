"""Native SolidCraft cylinder command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import PrimitiveCommand


@dataclass(frozen=True)
class CylinderCommand(PrimitiveCommand):
    """Create or combine a native cylinder using millimeter coordinates."""

    primitive_name = "cylinder"

    diameter: float | str
    height: float | str
    base: tuple[float | str, float | str, float | str]
    axis: str | tuple[float, float, float]
    body_name: str | None
    operation: str = "new"

    def geometry_parameters(self) -> dict[str, object]:
        """Return the authored cylinder geometry fields."""
        return {
            "diameter": self.diameter,
            "height": self.height,
            "base": list(self.base),
            "axis": self.axis if isinstance(self.axis, str) else list(self.axis),
        }
