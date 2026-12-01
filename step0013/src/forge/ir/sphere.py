"""Backend-neutral centered sphere intent."""

from dataclasses import dataclass

from forge.ir.dimensions import positive_dimension


@dataclass(frozen=True)
class SphereIR:
    """A centered sphere defined by its positive radius in millimeters."""

    radius: float

    def __post_init__(self) -> None:
        """Validate the radius."""
        object.__setattr__(self, "radius", positive_dimension(self.radius, "radius"))

    def to_dict(self) -> dict[str, object]:
        """Return the sphere inspection representation."""
        return {"type": "sphere", "radius": self.radius}
