"""Backend-independent model intent."""

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives3d.primitive import CentrallySymmetricPrimitiveIR, ScalarXYZ
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.frame import XYZ, Frame

if TYPE_CHECKING:
    from cbpf.ir.shape import Shape3DIR


@dataclass(frozen=True)
class BoxIR(CentrallySymmetricPrimitiveIR):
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

    def allows_feature_name(self) -> bool:
        """A Box creation retains its existing feature-name eligibility."""
        return True

    def half_extents(self) -> ScalarXYZ:
        """Return exact authored box half dimensions."""
        return (
            scale_scalar(self.length, 0.5),
            scale_scalar(self.width, 0.5),
            scale_scalar(self.height, 0.5),
        )

    def material_vertex_offset(self, anchor: Anchor) -> ScalarXYZ:
        """A complete Box corner is an actual material vertex."""
        return self.anchor_offset(anchor)

    def local_cardinal_half_extents(self) -> ScalarXYZ:
        """Return local box supports; the authored axes are Cartesian."""
        return self.half_extents()

    def associative_datum(
        self, owner: "Shape3DIR", normal: XYZ
    ) -> tuple[ScalarXYZ, Frame] | None:
        """Supply qualified analytic support when participating in a join."""
        return owner.primitive_cardinal_datum(normal, snap=False)

    def reoriented(self, frame: Frame) -> "BoxIR":
        """Permute authored dimensions for a Cartesian attachment frame."""
        axes = (frame.x, frame.y, frame.z)
        if any(
            not math.isclose(max(map(abs, axis)), 1, abs_tol=1e-12) for axis in axes
        ):
            raise ForgeError(
                "UNSUPPORTED_ATTACHMENT",
                "Non-Cartesian box rotation is deferred.",
                "model_definition",
            )
        sizes = (self.length, self.width, self.height)
        # Exact Cartesian permutations preserve symbolic dimensions.
        world_sizes = tuple(
            sizes[max(range(3), key=lambda j: abs(axes[j][i]))] for i in range(3)
        )
        return BoxIR(*world_sizes)

    def to_dict(self) -> dict[str, object]:
        """Return the box inspection representation."""
        return {
            "type": "box",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "height": dimension_dict(self.height),
        }
