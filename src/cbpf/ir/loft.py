"""Neutral ordered two-section loft intent."""

from dataclasses import dataclass
from typing import TYPE_CHECKING

from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, add_xyz, scale_xyz
from cbpf.ir.operations.history import OperandReference, Shape3DOperationIR
from cbpf.ir.scalar import maximum_scalar, scalar_value, scale_scalar
from cbpf.ir.sketch import SketchIR, Text2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, Frame, dot
from cbpf.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from cbpf.ir.shape import Shape3DIR


@dataclass(frozen=True)
class LoftIR(Shape3DOperationIR):
    """Two distinct standalone closed sections in their authored order."""

    def has_associative_datum(self) -> bool:
        """Keep the existing authored loft reference eligibility."""
        return True

    def associative_datum(
        self, owner: "Shape3DIR", normal: XYZ
    ) -> tuple[ScalarXYZ, Frame]:
        """Resolve the exact authored support of the loft sections."""
        support = self.support_extent(normal)
        point = add_xyz(owner.position, scale_xyz(support, normal, snap=False))
        return point, Frame().cardinal(normal)

    def allows_join_operand_reference(self) -> bool:
        """Retain this family's existing independent join-reference eligibility."""
        return True

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Retain exact ordered section identities, not merged contour names."""
        return tuple(OperandReference("profile", section) for section in self.sections)

    sections: tuple[SketchIR, SketchIR]

    def __post_init__(self) -> None:
        """Require one region per section and distinct parallel planes."""
        if (
            not isinstance(self.sections, tuple)
            or len(self.sections) != 2
            or not all(isinstance(s, SketchIR) for s in self.sections)
        ):
            raise _invalid("Expected exactly two completed sketch sections.")
        first, second = self.sections
        if (
            not isinstance(first.plane, Plane)
            or first.plane is not second.plane
            or first is second
            or scalar_value(first.offset) == scalar_value(second.offset)
            or any(
                s.origin is not None
                or s.rotation is not None
                or s.open_path is not None
                or len(s.entities) != 1
                or s.patterns
                or isinstance(s.entity_geometry(0), Text2DIR)
                for s in self.sections
            )
        ):
            raise _invalid("Expected single profiles on distinct parallel planes.")

    def support_extent(self, normal: XYZ) -> ScalarValue:
        """Resolve qualified cap support along the section axis."""
        first, second = self.sections
        axis = first.standard_basis().z
        projection = dot(normal, axis)
        if abs(projection) != 1:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Loft datum requires a normal parallel to its section axis.",
                "model_definition",
            )
        a = scale_scalar(first.offset, projection)
        b = scale_scalar(second.offset, projection)
        return maximum_scalar(a, b)

    def to_dict(self) -> dict[str, object]:
        """Retain the ordered associative sections."""
        return {
            "type": "loft",
            "sections": [s.to_dict() for s in self.sections],
        }


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_LOFT", message, "model_definition")
