"""Neutral native revolution intent and an owner-local axis line."""

from dataclasses import dataclass, field

from forge.ir.coordinates import ScalarValue, ScalarXYZ, scalar_coordinates
from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import ScalarIR, scalar_value, scale_scalar
from forge.ir.sketch import SketchIR, Text2DIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ, dot
from forge.shared.geometry.plane import Plane, standard_frame
from forge.shared.geometry.vector import Vector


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
class RevolveIR:
    """One closed sketch revolved about a coplanar owner-local line."""

    source: SketchIR
    axis: AxisLineIR
    angle: ScalarValue = field(default=360, metadata={"unit_role": "deg"})
    sym: bool = False

    def __post_init__(self) -> None:
        """Reject ambiguous profiles and non-associative axis placement."""
        if (
            not isinstance(self.source, SketchIR)
            or not isinstance(self.source.plane, Plane)
            or self.source.origin is not None
            or self.source.rotation is not None
            or len(self.source.entities) != 1
            or self.source.patterns
            or isinstance(self.source.entities[0], Text2DIR)
        ):
            raise _invalid("Expected one standalone closed sketch profile.")
        if not isinstance(self.axis, AxisLineIR) or type(self.sym) is not bool:
            raise _invalid("Expected an axis line and boolean sym.")
        angle = positive_scalar_dimension(self.angle, "angle")
        if scalar_value(angle) > 360:
            raise _invalid("Angle must be at most 360 degrees.")
        object.__setattr__(self, "angle", angle)
        normal = standard_frame(self.source.plane).z
        if abs(dot(self.axis.direction, normal)) > 1e-12:
            raise _invalid("Axis direction must lie in the sketch plane.")
        index = next(i for i, value in enumerate(normal) if value != 0)
        expected = scale_scalar(self.source.offset, normal[index])
        actual = self.axis.origin[index]
        if isinstance(expected, ScalarIR) or isinstance(actual, ScalarIR):
            coplanar = expected == actual
        else:
            coplanar = abs(expected - actual) < 1e-9
        if not coplanar:
            raise _invalid("Axis origin must follow the authored sketch plane offset.")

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
