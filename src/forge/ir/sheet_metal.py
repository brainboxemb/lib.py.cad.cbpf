"""Native-independent sheet rules and authored blank geometry."""

from dataclasses import dataclass, field

from forge.ir.coordinates import ScalarValue
from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import scalar_value
from forge.ir.sketch import SketchIR, Text2DIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.plane import Plane


@dataclass(frozen=True)
class SheetRuleIR:
    """One named sheet rule with associative manufacturing dimensions."""

    name: str
    thickness: ScalarValue
    bend_radius: ScalarValue
    k_factor: ScalarValue = field(default=0.5, metadata={"unit_role": ""})

    def __post_init__(self) -> None:
        """Keep exact scalar intent and the production positive rule domain."""
        if (
            not isinstance(self.name, str)
            or not self.name.strip()
            or len(self.name.strip().encode("utf-8")) > 128
        ):
            raise _invalid("Expected a nonempty sheet rule name.")
        object.__setattr__(self, "name", self.name.strip())
        for name in ("thickness", "bend_radius", "k_factor"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if scalar_value(self.k_factor) >= 1:
            raise _invalid("Sheet rule K-factor must be between zero and one.")

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored rule, not evaluated native rule state."""
        return {
            "name": self.name,
            "thickness": dimension_dict(self.thickness),
            "bend_radius": dimension_dict(self.bend_radius),
            "k_factor": dimension_dict(self.k_factor),
        }


@dataclass(frozen=True)
class SheetBaseIR:
    """One closed sketch blank and its native sheet rule intent."""

    blank: SketchIR
    rule: SheetRuleIR

    def __post_init__(self) -> None:
        """Enforce the existing production single closed XY blank contract."""
        if (
            not isinstance(self.blank, SketchIR)
            or self.blank.plane is not Plane.XY
            or self.blank.offset != 0
            or self.blank.origin is not None
            or self.blank.rotation is not None
            or self.blank.patterns
            or len(self.blank.entities) != 1
            or isinstance(self.blank.entities[0], Text2DIR)
        ):
            raise _invalid("Sheet base requires one standalone closed XY profile.")
        if not isinstance(self.rule, SheetRuleIR):
            raise _invalid("Expected a typed sheet rule.")

    def to_dict(self) -> dict[str, object]:
        """Preserve native sheet intent distinct from an ordinary extrusion."""
        return {
            "type": "sheet_base",
            "blank": self.blank.to_dict(),
            "rule": self.rule.to_dict(),
        }


@dataclass(frozen=True)
class SheetContourFlangeIR:
    """Native sheet swept along a connected open sketch chain."""

    contour: SketchIR
    rule: SheetRuleIR
    distance: ScalarValue
    flip: bool = False
    reverse: bool = False

    def __post_init__(self) -> None:
        """Validate the exact open contour and positive sweep distance."""
        if not isinstance(self.contour, SketchIR) or self.contour.open_chain is None:
            raise _invalid("Contour flange requires one open sketch chain.")
        if not isinstance(self.rule, SheetRuleIR):
            raise _invalid("Expected a typed sheet rule.")
        object.__setattr__(
            self, "distance", positive_scalar_dimension(self.distance, "distance")
        )
        if not isinstance(self.flip, bool) or not isinstance(self.reverse, bool):
            raise _invalid("Expected boolean contour flange orientation.")

    def to_dict(self) -> dict[str, object]:
        """Serialize native-independent contour flange intent."""
        return {
            "type": "sheet_contour_flange",
            "contour": self.contour.to_dict(),
            "rule": self.rule.to_dict(),
            "distance": dimension_dict(self.distance),
            "flip": self.flip,
            "reverse": self.reverse,
        }


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_SHEET_METAL", message, "model_definition")
