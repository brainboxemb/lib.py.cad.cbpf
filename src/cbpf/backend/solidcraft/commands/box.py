"""Native SolidCraft box creation command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import PrimitiveCommand


@dataclass(frozen=True)
class BoxCommand(PrimitiveCommand):
    """Create a new SolidCraft box at its native corner position.

    Dimensions and corner coordinates use millimeters. Unlike BoxIR,
    this object represents a concrete SolidCraft operation.

    Attributes:
        length: Dimension along X.
        width: Dimension along Y.
        height: Dimension along Z.
        corner: Minimum XYZ coordinates in millimeters.
        body_name: Requested native body name.
    """

    primitive_name = "box"

    length: float | str
    width: float | str
    height: float | str
    corner: tuple[float | str, float | str, float | str] | None
    body_name: str | None
    operation: str = "new"
    center: tuple[float | str, float | str, float | str] | None = None
    feature_name: str | None = None

    def geometry_parameters(self) -> dict[str, object]:
        """Return the authored box geometry fields."""
        params: dict[str, object] = {
            "length": self.length,
            "width": self.width,
            "height": self.height,
        }
        if self.center is not None:
            params["center"] = list(self.center)
        elif self.corner is not None:
            params["corner"] = list(self.corner)
        else:
            raise ValueError("Native box position has not been specified.")
        return params

    def creation_parameters(self) -> dict[str, object]:
        """Preserve the optional feature name of a new Box."""
        params = super().creation_parameters()
        if self.feature_name is not None:
            params["name"] = self.feature_name
        return params
