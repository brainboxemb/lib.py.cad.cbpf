"""Backend-neutral centered sphere intent."""

from dataclasses import dataclass

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives3d.primitive import CentrallySymmetricPrimitiveIR, ScalarXYZ
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.geometry.frame import Frame


@dataclass(frozen=True)
class SphereIR(CentrallySymmetricPrimitiveIR):
    """A centered sphere defined by its positive radius in millimeters."""

    radius: float | ScalarIR

    def __post_init__(self) -> None:
        """Validate the radius."""
        object.__setattr__(
            self, "radius", positive_scalar_dimension(self.radius, "radius")
        )

    def half_extents(self) -> ScalarXYZ:
        """Return the identical support radius on all three axes."""
        return (self.radius, self.radius, self.radius)

    def local_cardinal_half_extents(self) -> ScalarXYZ:
        """Return equal radial supports, retaining the authored datum expression."""
        # Keep the qualified symbolic occurrence datum's diameter/2 expression.
        radius = self.radius
        if isinstance(radius, ScalarIR):
            radius = scale_scalar(scale_scalar(radius, 2), 0.5)
        return radius, radius, radius

    def reoriented(self, frame: Frame) -> "SphereIR":
        """A sphere retains its original geometry under rotation."""
        return self

    def to_dict(self) -> dict[str, object]:
        """Return the sphere inspection representation."""
        return {"type": "sphere", "radius": dimension_dict(self.radius)}
