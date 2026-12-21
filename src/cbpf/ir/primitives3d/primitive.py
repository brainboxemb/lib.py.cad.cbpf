"""Neutral analytical properties of authored solid primitives."""

from abc import ABC, abstractmethod

from cbpf.ir.coordinates import add_xyz, negate_xyz
from cbpf.ir.operations.history import Shape3DOperationIR
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.frame import Frame
from cbpf.shared.geometry.scale_pivot import ScalePivot

Scalar = float | ScalarIR
ScalarXYZ = tuple[Scalar, Scalar, Scalar]


class PrimitiveGeometryIR(Shape3DOperationIR, ABC):
    """Common contract for authored primitives, not realized CAD topology."""

    def allows_join_operand_reference(self) -> bool:
        """Retain this family's existing independent join-reference eligibility."""
        return True

    @abstractmethod
    def half_extents(self) -> ScalarXYZ:
        """Return exact axis-aligned half extents as authored expressions."""

    def local_cardinal_half_extents(self) -> ScalarXYZ | None:
        """Return qualified local datum extents, never infer them from world bounds."""
        return None

    def orientation_frame(self) -> Frame:
        """Return the authored orientation, independent of actual topology."""
        return Frame()

    def reoriented(self, frame: Frame) -> "PrimitiveGeometryIR":
        """Return the equivalent primitive in a qualified orientation."""
        raise ForgeError(
            "UNSUPPORTED_ATTACHMENT",
            "Relative attachment is not qualified for this primitive's datums.",
            "model_definition",
        )

    def anchor_offset(self, anchor: Anchor) -> ScalarXYZ:
        """Compute the symbolic offset of a bounds anchor from the center."""
        x, y, z = self.half_extents()
        sx, sy, sz = anchor.vector
        return (scale_scalar(x, sx), scale_scalar(y, sy), scale_scalar(z, sz))

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return the backend-neutral inspection representation."""


class CentrallySymmetricPrimitiveIR(PrimitiveGeometryIR, ABC):
    """Primitive whose center of symmetry coincides with its bounds center."""

    def scale_pivot_relative(self, anchor: Anchor, pivot: ScalePivot) -> ScalarXYZ:
        """Resolve a center or supported material vertex from the authored anchor."""
        delta = negate_xyz(self.anchor_offset(anchor))
        if pivot.kind == "center":
            return delta
        if pivot.anchor is None:
            raise ForgeError(
                "INVALID_SCALE",
                "Material vertex pivots require an original Box.",
                "model_definition",
            )
        return add_xyz(delta, self.material_vertex_offset(pivot.anchor))

    def material_vertex_offset(self, anchor: Anchor) -> ScalarXYZ:
        """Reject a bounds corner that is not a supported material vertex."""
        raise ForgeError(
            "INVALID_SCALE",
            "Material vertex pivots require an original Box.",
            "model_definition",
        )
