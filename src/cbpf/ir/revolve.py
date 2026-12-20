"""Neutral native revolution intent and an owner-local axis line."""

from dataclasses import dataclass, field

from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, project_xyz, scalar_coordinates
from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.operations.history import OperandReference, Shape3DOperationIR
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.ir.sketch import SketchIR, Text2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, dot
from cbpf.shared.geometry.plane import Plane
from cbpf.shared.geometry.vector import Vector


@dataclass(frozen=True)
class AxisLineIR:
    """An infinite line through a symbolic point in the owner frame."""

    origin: ScalarXYZ
    direction: XYZ

    def __post_init__(self) -> None:
        """Validate coordinates and normalize the fixed direction."""
        object.__setattr__(self, "origin", scalar_coordinates(*self.origin))
        object.__setattr__(self, "direction", Vector(*self.direction).unit_vector())

    def to_dict(self) -> dict[str, object]:
        """Retain the authored point and fixed unit direction."""
        return {
            "origin": [dimension_dict(value) for value in self.origin],
            "direction": list(self.direction),
        }


@dataclass(frozen=True)
class RevolveIR(Shape3DOperationIR):
    """One closed sketch revolved about a coplanar owner-local line."""

    def allows_join_operand_reference(self) -> bool:
        """Retain this family's existing independent join-reference eligibility."""
        return True

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Retain the authored section and axis as distinct roles."""
        return (
            OperandReference("profile", self.source),
            OperandReference("axis", self.axis),
        )

    source: SketchIR
    axis: AxisLineIR
    angle: ScalarValue = field(default=360, metadata={"unit_role": "deg"})
    sym: bool = False

    def __post_init__(self) -> None:
        """Reject ambiguous profiles and non-associative axis placement."""
        if (
            not isinstance(self.source, SketchIR)
            or not isinstance(self.source.plane, (Plane, ConstructionPlaneIR))
            or self.source.open_path is not None
            or len(self.source.entities) != 1
            or self.source.patterns
            or isinstance(self.source.entity_geometry(0), Text2DIR)
        ):
            raise _invalid("Expected one standalone closed sketch profile.")
        if not isinstance(self.axis, AxisLineIR) or type(self.sym) is not bool:
            raise _invalid("Expected an axis line and boolean sym.")
        angle = positive_scalar_dimension(self.angle, "angle")
        if scalar_value(angle) > 360:
            raise _invalid("Angle must be at most 360 degrees.")
        object.__setattr__(self, "angle", angle)
        if isinstance(self.source.plane, ConstructionPlaneIR) and any(
            isinstance(value, ScalarIR)
            for angles in self.source.plane.rotations
            for value in angles
        ):
            raise _invalid("Revolve currently requires fixed sketch rotation.")
        normal = self.source.standard_basis().z
        if abs(dot(self.axis.direction, normal)) > 1e-12:
            raise _invalid("Axis direction must lie in the sketch plane.")
        expected = project_xyz(self.source.standard_origin(), normal)
        actual = project_xyz(self.axis.origin, normal)
        if isinstance(expected, ScalarIR) or isinstance(actual, ScalarIR):
            coplanar = expected == actual
        else:
            coplanar = abs(expected - actual) < 1e-9
        if not coplanar:
            raise _invalid("Axis origin must lie in the authored sketch plane.")

    def to_dict(self) -> dict[str, object]:
        """Retain the exact source, axis and sweep."""
        return {
            "type": "revolve",
            "source": self.source.to_dict(),
            "axis": self.axis.to_dict(),
            "angle": dimension_dict(self.angle),
            "sym": self.sym,
        }


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_REVOLVE", message, "model_definition")
