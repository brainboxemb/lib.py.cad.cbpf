"""Ordered open sketch intent, deliberately distinct from closed profiles."""

from dataclasses import dataclass
from typing import Literal

from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.primitives2d.contour import ArcThroughSegmentIR, LineSegmentIR
from cbpf.ir.primitives2d.profile import (
    invalid_contour,
    invalid_solver_seed,
    numeric_point,
    validate_arc_points,
    validate_label,
    validate_position,
)
from cbpf.ir.scalar import ScalarIR


@dataclass(frozen=True)
class TangentArcSegmentIR:
    """An arc tangent to the preceding straight segment."""

    name: str

    def __post_init__(self) -> None:
        """Validate the semantic arc name."""
        validate_label(self.name)

    def solver_curve_kind(self) -> Literal["unsupported"]:
        """Retain the tangent-arc restriction for sketch relationships."""
        return "unsupported"

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Refuse the existing tangent-arc seed limitation."""
        raise invalid_solver_seed(
            "Related open chains require line or three-point arc seeds."
        )

    def to_dict(self) -> dict[str, object]:
        """Retain tangent arc intent."""
        return {"type": "arc_tangent", "name": self.name}


@dataclass(frozen=True)
class OpenChainIR(Shape2DIR):
    """Connected open path with one more point than segment."""

    points: tuple[tuple[float | ScalarIR, float | ScalarIR], ...]
    segments: tuple[LineSegmentIR | ArcThroughSegmentIR | TangentArcSegmentIR, ...]

    def __post_init__(self) -> None:
        """Validate open connectivity and the supported arc domain."""
        if (
            not isinstance(self.points, tuple)
            or not isinstance(self.segments, tuple)
            or not self.segments
            or len(self.points) != len(self.segments) + 1
            or not all(
                isinstance(s, (LineSegmentIR, ArcThroughSegmentIR, TangentArcSegmentIR))
                for s in self.segments
            )
        ):
            raise invalid_contour("Expected one connected open chain.")
        for point in self.points:
            validate_position(point)
        if numeric_point(self.points[0]) == numeric_point(self.points[-1]):
            raise invalid_contour("Open chain must remain open.")
        if len({s.name for s in self.segments}) != len(self.segments):
            raise invalid_contour("Duplicate open chain segment name.")
        for i, segment in enumerate(self.segments):
            if numeric_point(self.points[i]) == numeric_point(self.points[i + 1]):
                raise invalid_contour("Zero-length open chain segment.")
            if isinstance(segment, ArcThroughSegmentIR):
                validate_arc_points(self.points[i], self.points[i + 1], segment.through)
            if isinstance(segment, TangentArcSegmentIR) and (
                i == 0
                or not isinstance(self.segments[i - 1], LineSegmentIR)
                or any(isinstance(v, ScalarIR) for v in self.points[i + 1])
            ):
                raise invalid_contour(
                    "Tangent arc requires a preceding line and fixed endpoint."
                )

    def is_profile_expression(self) -> bool:
        """An open path does not define a material region."""
        return False

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Expose the original open-path coordinates and segment seed values."""
        return (
            *(value for point in self.points for value in point),
            *(
                value
                for segment in self.segments
                for value in segment.solver_seed_values()
            ),
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize ordered authored points and segments."""
        return {
            "type": "open_chain",
            "points": [[dimension_dict(v) for v in point] for point in self.points],
            "segments": [s.to_dict() for s in self.segments],
        }
