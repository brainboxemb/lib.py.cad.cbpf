"""Target-dependent drilling intent and typed hole options."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import TYPE_CHECKING, Literal

from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, scalar_coordinates
from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.operations.history import (
    LegacyPatternRole,
    Lineage,
    OperandReference,
    Relation,
    SourceContinuity,
)
from cbpf.ir.operations.origin import SourceOperationIR
from cbpf.ir.scalar import scalar_value
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Vector
from cbpf.shared.geometry.frame import XYZ

if TYPE_CHECKING:
    from cbpf.ir.shape import Face, ShapeIR


class Depth(Enum):
    """Extent of a target-dependent hole."""

    THROUGH_ALL = "through_all"


@dataclass(frozen=True)
class CounterboreIR:
    """Cylindrical recess dimensions for a drilled hole."""

    diameter: ScalarValue
    depth: ScalarValue

    def __post_init__(self) -> None:
        """Validate positive recess dimensions."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "counterbore_d")
        )
        object.__setattr__(
            self, "depth", positive_scalar_dimension(self.depth, "counterbore_depth")
        )

    def validate_for(
        self, diameter: ScalarValue | None, depth: ScalarValue | Depth
    ) -> None:
        """Validate recess size against the exact drill intent."""
        _validate_recess(self.diameter, diameter)
        if not isinstance(depth, Depth) and scalar_value(self.depth) >= scalar_value(
            depth
        ):
            raise ForgeError(
                "INVALID_HOLE",
                "Counterbore depth must be less than drill depth.",
                "model_definition",
            )

    def to_dict(self) -> dict[str, object]:
        """Retain the recess dimensions."""
        return {
            "type": "counterbore",
            "diameter": dimension_dict(self.diameter),
            "depth": dimension_dict(self.depth),
        }


@dataclass(frozen=True)
class CountersinkIR:
    """Conical recess diameter and included angle in degrees."""

    diameter: ScalarValue
    angle: ScalarValue = field(metadata={"unit_role": "deg"})

    def __post_init__(self) -> None:
        """Validate the initial diameter and included angle."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "countersink_d")
        )
        angle = positive_scalar_dimension(self.angle, "countersink_angle")
        if scalar_value(angle) >= 180:
            raise ForgeError(
                "INVALID_HOLE",
                "Expected an angle below 180 degrees.",
                "model_definition",
            )
        object.__setattr__(self, "angle", angle)

    def validate_for(
        self, diameter: ScalarValue | None, depth: ScalarValue | Depth
    ) -> None:
        """Validate recess size against the exact drill intent."""
        _validate_recess(self.diameter, diameter)

    def to_dict(self) -> dict[str, object]:
        """Retain the recess diameter and included angle."""
        return {
            "type": "countersink",
            "diameter": dimension_dict(self.diameter),
            "angle": dimension_dict(self.angle),
        }


@dataclass(frozen=True)
class HoleThreadIR:
    """Native tapped-hole designation and optional modeled groove."""

    thread: str
    hand: Literal["right", "left"] = "right"
    depth: ScalarValue | None = None
    modeled: bool = False
    ease_out: ScalarValue | Literal["standard", "short"] | None = None

    def __post_init__(self) -> None:
        """Validate thread options independent of the native standard table."""
        if (
            not isinstance(self.thread, str)
            or not self.thread.strip()
            or self.hand not in ("right", "left")
            or type(self.modeled) is not bool
        ):
            raise ForgeError(
                "INVALID_HOLE", "Invalid tapped-hole options.", "model_definition"
            )
        if self.depth is not None:
            object.__setattr__(
                self, "depth", positive_scalar_dimension(self.depth, "thread_depth")
            )
        if self.ease_out is not None:
            if not self.modeled:
                raise ForgeError(
                    "INVALID_HOLE",
                    "Ease-out requires modeled thread.",
                    "model_definition",
                )
            if isinstance(self.ease_out, str):
                if self.ease_out not in ("standard", "short"):
                    raise ForgeError(
                        "INVALID_HOLE", "Unknown thread ease-out.", "model_definition"
                    )
            else:
                object.__setattr__(
                    self,
                    "ease_out",
                    positive_scalar_dimension(self.ease_out, "ease_out"),
                )

    def validate_for(
        self, diameter: ScalarValue | None, depth: ScalarValue | Depth
    ) -> None:
        """Validate a blind thread against the exact drill intent."""
        if (
            self.depth is not None
            and not isinstance(depth, Depth)
            and scalar_value(self.depth) > scalar_value(depth)
        ):
            raise ForgeError(
                "INVALID_HOLE", "Thread exceeds drill depth.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Retain the authored thread and groove options."""
        return {
            "type": "threaded",
            "thread": self.thread,
            "hand": self.hand,
            "depth": None if self.depth is None else dimension_dict(self.depth),
            "modeled": self.modeled,
            "ease_out": (
                self.ease_out
                if isinstance(self.ease_out, str) or self.ease_out is None
                else dimension_dict(self.ease_out)
            ),
        }


@dataclass(frozen=True)
class HoleIR(SourceOperationIR):
    """Ordered drilling operation on exactly one source body."""

    def legacy_pattern_role(self) -> LegacyPatternRole:
        """Retain the original drilling index in the legacy cut group."""
        return LegacyPatternRole.CUT

    def provides_named_feature_faces(self) -> bool:
        """A named hole supplies its qualified generated face references."""
        return True

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact placement reference when one was authored."""
        if self.face is None:
            return ()
        return (OperandReference("support_face", self.face),)

    source: ShapeIR
    diameter: ScalarValue | None
    depth: ScalarValue | Depth
    entry: ScalarXYZ
    direction: XYZ | None
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None = None
    face: Face | None = None
    authored_source: object | None = field(default=None, compare=False, repr=False)
    tip_angle_deg: ScalarValue | None = field(
        default=None, metadata={"unit_role": "deg"}
    )

    def lineage(self) -> Lineage:
        """Preserve the applied native operand's exact authored identity."""
        keys = () if self.authored_source is None else (self.authored_source,)
        return Lineage(
            self.source,
            source_keys=keys,
            relation=Relation.CUT,
            source_continuity=SourceContinuity.RETAIN,
        )

    def __post_init__(self) -> None:
        """Validate initial dimensions and retain symbolic entry coordinates."""
        from cbpf.ir.shape import Face, ShapeIR

        if not isinstance(self.source, ShapeIR):
            raise ForgeError(
                "INVALID_HOLE", "Expected one receiver body.", "model_definition"
            )
        if self.diameter is not None:
            object.__setattr__(
                self, "diameter", positive_scalar_dimension(self.diameter, "diameter")
            )
        elif not isinstance(self.options, HoleThreadIR):
            raise ForgeError(
                "INVALID_HOLE", "Expected a drill diameter.", "model_definition"
            )
        if not isinstance(self.depth, Depth):
            object.__setattr__(
                self, "depth", positive_scalar_dimension(self.depth, "depth")
            )
        object.__setattr__(
            self, "tip_angle_deg", validate_tip_angle(self.tip_angle_deg, self.depth)
        )
        object.__setattr__(self, "entry", scalar_coordinates(*self.entry))
        if self.face is not None and (
            not isinstance(self.face, Face) or self.face.owner is not self.source
        ):
            raise ForgeError(
                "INVALID_HOLE", "Expected the exact receiver face.", "model_definition"
            )
        if self.direction is not None:
            object.__setattr__(self, "direction", Vector(*self.direction).unit_vector())
        options = self.options
        if isinstance(options, (CounterboreIR, CountersinkIR, HoleThreadIR)):
            options.validate_for(self.diameter, self.depth)
        elif options is not None:
            raise ForgeError(
                "INVALID_HOLE", "Expected typed hole options.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Retain the receiver, entry and dimensions, not backend identifiers."""
        result: dict[str, object] = {
            "type": "hole",
            "source": self.source.to_dict(),
            "diameter": (
                None if self.diameter is None else dimension_dict(self.diameter)
            ),
            "depth": (
                self.depth.value
                if isinstance(self.depth, Depth)
                else dimension_dict(self.depth)
            ),
            "entry": [dimension_dict(value) for value in self.entry],
            "direction": None if self.direction is None else list(self.direction),
            "options": None if self.options is None else self.options.to_dict(),
        }
        if self.tip_angle_deg is not None:
            result["tip_angle_deg"] = dimension_dict(self.tip_angle_deg)
        if self.face is not None:
            result["face"] = self.face.selector.value
            if self.face.local:
                result["face_frame"] = "local"
        return result


def validate_tip_angle(
    angle: ScalarValue | None, depth: ScalarValue | Depth
) -> ScalarValue | None:
    """Validate an included drill point angle without freezing its expression."""
    if angle is None:
        return None
    if isinstance(depth, Depth):
        raise ForgeError(
            "INVALID_HOLE", "A drill point requires a blind depth.", "model_definition"
        )
    angle = positive_scalar_dimension(angle, "tip_angle_deg")
    if not 0.115 < scalar_value(angle) <= 180:
        raise ForgeError(
            "INVALID_HOLE",
            "Drill point angle must be greater than 0.115 and at most 180 degrees.",
            "model_definition",
        )
    return angle


def _validate_recess(recess: ScalarValue, diameter: ScalarValue | None) -> None:
    if diameter is None or scalar_value(recess) <= scalar_value(diameter):
        raise ForgeError(
            "INVALID_HOLE",
            "Recess diameter must exceed drill diameter.",
            "model_definition",
        )
