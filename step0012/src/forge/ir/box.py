"""Backend-independent model intent."""

from dataclasses import dataclass

from forge.ir.dimensions import positive_dimension


@dataclass(frozen=True)
class BoxIR:
    """Immutable box centered on the XYZ origin, in millimeters.

    Attributes:
        length: Positive X dimension.
        width: Positive Y dimension.
        height: Positive Z dimension.
    """

    length: float
    width: float
    height: float

    def __post_init__(self) -> None:
        """Validate and normalize every dimension, including direct IR input."""
        for name in ("length", "width", "height"):
            object.__setattr__(
                self, name, positive_dimension(getattr(self, name), name)
            )

    def to_dict(self) -> dict[str, object]:
        """Return the box inspection representation."""
        return {
            "type": "box",
            "length": self.length,
            "width": self.width,
            "height": self.height,
        }
