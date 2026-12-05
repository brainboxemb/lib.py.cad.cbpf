"""Backend-independent model intent."""

from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.primitives3d.primitive import PrimitiveGeometryIR, ScalarXYZ
from forge.ir.scalar import ScalarIR, scale_scalar


@dataclass(frozen=True)
class BoxIR(PrimitiveGeometryIR):
    """Immutable box centered on the XYZ origin, in millimeters.

    Attributes:
        length: Positive X dimension.
        width: Positive Y dimension.
        height: Positive Z dimension.
    """

    length: float | ScalarIR
    width: float | ScalarIR
    height: float | ScalarIR

    def __post_init__(self) -> None:
        """Validate and normalize every dimension, including direct IR input."""
        for name in ("length", "width", "height"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )

    def half_extents(self) -> ScalarXYZ:
        """Return exact authored box half dimensions."""
        return (
            scale_scalar(self.length, 0.5),
            scale_scalar(self.width, 0.5),
            scale_scalar(self.height, 0.5),
        )

    def local_cardinal_half_extents(self) -> ScalarXYZ:
        """Return local box supports; the authored axes are Cartesian."""
        return self.half_extents()

    def to_dict(self) -> dict[str, object]:
        """Return the box inspection representation."""
        return {
            "type": "box",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "height": dimension_dict(self.height),
        }
