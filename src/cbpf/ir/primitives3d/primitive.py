"""Neutral analytical properties of authored solid primitives."""

from abc import ABC, abstractmethod

from cbpf.ir.operations.history import OperationIR
from cbpf.ir.scalar import ScalarIR, scale_scalar
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.frame import Frame

Scalar = float | ScalarIR
ScalarXYZ = tuple[Scalar, Scalar, Scalar]


class PrimitiveGeometryIR(OperationIR, ABC):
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
