"""Profile and guide inputs for swept solids."""

from dataclasses import dataclass, field

from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.operations.history import OperandReference, Shape3DOperationIR
from cbpf.ir.primitives2d.path import LineSegmentIR, TangentArcSegmentIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch import SketchIR, Text2DIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class SweepIR(Shape3DOperationIR):
    """Carry one closed profile along an open guide."""

    source: SketchIR
    path: SketchIR
    scale: ScalarValue = field(default=1, metadata={"unit_role": ""})

    def __post_init__(self) -> None:
        """Check section, guide and end size."""
        _profile(self.source)
        _guide(self.path)
        positive_scalar_dimension(self.scale, "scale")

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Retain the two original sketches."""
        return (
            OperandReference("profile", self.source),
            OperandReference("guide", self.path),
        )

    def to_dict(self) -> dict[str, object]:
        """Describe both sketches and the scale ratio."""
        return dict(
            type="sweep",
            source=self.source.to_dict(),
            path=self.path.to_dict(),
            scale=dimension_dict(self.scale),
        )


@dataclass(frozen=True)
class PipeIR(Shape3DOperationIR):
    """Circular stock along a guide, optionally hollow."""

    path: SketchIR
    d: ScalarValue
    wall: ScalarValue | None = None

    def __post_init__(self) -> None:
        """Reject an empty bore or a closed path."""
        _guide(self.path)
        positive_scalar_dimension(self.d, "d")
        if self.wall is not None:
            positive_scalar_dimension(self.wall, "wall")
            if 2 * scalar_value(self.wall) >= scalar_value(self.d):
                raise _invalid("Pipe wall must be below half the diameter.")

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Retain the original guide."""
        return (OperandReference("guide", self.path),)

    def to_dict(self) -> dict[str, object]:
        """Describe the outer diameter and optional wall."""
        return dict(
            type="pipe",
            path=self.path.to_dict(),
            d=dimension_dict(self.d),
            wall=None if self.wall is None else dimension_dict(self.wall),
        )


@dataclass(frozen=True)
class CoilIR(Shape3DOperationIR):
    """A helical solid about Z with two independent quantities."""

    source: SketchIR | None
    d: ScalarValue | None
    section_d: ScalarValue | None
    pitch: ScalarValue | None
    height: ScalarValue | None
    turns: ScalarValue | None = field(metadata={"unit_role": ""})

    def __post_init__(self) -> None:
        """Keep exactly one section definition and two helix dimensions."""
        for key in ("pitch", "height", "turns", "d", "section_d"):
            value = getattr(self, key)
            if value is not None:
                positive_scalar_dimension(value, key)

        if self.source is None:
            if (
                self.d is None
                or self.section_d is None
                or scalar_value(self.d) <= scalar_value(self.section_d)
            ):
                raise _invalid("Use a centerline diameter larger than the wire.")
        else:
            _profile(self.source)
            if self.d is not None or self.section_d is not None:
                raise _invalid("A custom section already defines both diameters.")
        if sum(x is not None for x in (self.pitch, self.height, self.turns)) != 2:
            raise _invalid("Supply exactly two of pitch, height and turns.")

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Retain the section only when supplied."""
        return (
            () if self.source is None else (OperandReference("profile", self.source),)
        )

    def to_dict(self) -> dict[str, object]:
        """Report only the supplied quantities."""
        result: dict[str, object] = {"type": "coil", "axis": "Z"}
        if self.source is not None:
            result["source"] = self.source.to_dict()
        for key in ("pitch", "height", "turns", "d", "section_d"):
            value = getattr(self, key)
            if value is not None:
                result[key] = dimension_dict(value)
        return result


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_PROFILE_PATH", message, "model_definition")


def _guide(path: SketchIR) -> None:
    contour = path.open_path
    if (
        contour is None
        or path.patterns
        or not isinstance(contour.segments[0], LineSegmentIR)
        or len(contour.segments) > 2
        or (
            len(contour.segments) == 2
            and not isinstance(contour.segments[1], TangentArcSegmentIR)
        )
    ):
        raise _invalid("Use one open line with an optional tangent arc.")


def _profile(source: SketchIR) -> None:
    if (
        source.open_path is not None
        or len(source.entities) != 1
        or source.patterns
        or isinstance(source.entity_geometry(0), Text2DIR)
    ):
        raise _invalid("Use one closed profile.")
