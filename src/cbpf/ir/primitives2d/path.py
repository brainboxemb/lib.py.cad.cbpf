"""Ordered open and closed paths with one authored connectivity."""

from dataclasses import dataclass, replace
from typing import Literal, Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import (
    Entity2DIR,
    invalid_contour,
    invalid_solver_seed,
    numeric_point,
    validate_arc_points,
    validate_label,
    validate_position,
)
from cbpf.ir.scalar import ScalarIR, scale_scalar


@dataclass(frozen=True)
class PathVertexIR:
    """One vertex of an authored path."""

    point: tuple[float | ScalarIR, float | ScalarIR]
    name: str | None = None
    radius: float | ScalarIR | None = None

    def __post_init__(self) -> None:
        """Validate local coordinates and semantic identity."""
        validate_position(self.point)
        if self.name is not None:
            validate_label(self.name)
        if self.radius is not None:
            object.__setattr__(
                self, "radius", positive_scalar_dimension(self.radius, "radius")
            )

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored vertex."""
        result: dict[str, object] = {
            "point": [dimension_dict(value) for value in self.point],
        }
        if self.name is not None:
            result["name"] = self.name
        if self.radius is not None:
            result["radius"] = dimension_dict(self.radius)
        return result


@dataclass(frozen=True)
class LineSegmentIR:
    """One straight segment from its vertex to the next vertex."""

    name: str

    def __post_init__(self) -> None:
        """Validate the semantic segment name."""
        validate_label(self.name)

    def solver_curve_kind(self) -> Literal["line"]:
        """Identify a straight curve for sketch relationships."""
        return "line"

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """A straight segment has no additional authored seed coordinates."""
        return ()

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored segment."""
        return {"type": "line", "name": self.name}


@dataclass(frozen=True)
class ArcThroughSegmentIR:
    """An exact three-point arc, from its vertex to the next vertex."""

    name: str
    through: tuple[float | ScalarIR, float | ScalarIR]

    def __post_init__(self) -> None:
        """Validate authored identity and local through point."""
        validate_label(self.name)
        validate_position(self.through)

    def solver_curve_kind(self) -> Literal["arc"]:
        """Identify an original three-point arc for sketch relationships."""
        return "arc"

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Retain the exact authored intermediate point."""
        return self.through

    def to_dict(self) -> dict[str, object]:
        """Serialize exact arc intent, not a polyline approximation."""
        return {
            "type": "arc_three_point",
            "name": self.name,
            "through": [dimension_dict(value) for value in self.through],
        }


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
class PathIR(Entity2DIR):
    """One connected planar path, with an explicit material boundary role."""

    vertices: tuple[PathVertexIR, ...]
    segments: tuple[LineSegmentIR | ArcThroughSegmentIR | TangentArcSegmentIR, ...]
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)
    closed: bool = True

    def __post_init__(self) -> None:
        """Validate one connectivity while preserving open and closed restrictions."""
        if (
            type(self.closed) is not bool
            or not isinstance(self.vertices, tuple)
            or not isinstance(self.segments, tuple)
            or len(self.vertices) < 2
            or not self.segments
            or len(self.vertices) != len(self.segments) + int(not self.closed)
            or not all(isinstance(v, PathVertexIR) for v in self.vertices)
            or not all(
                isinstance(s, (LineSegmentIR, ArcThroughSegmentIR, TangentArcSegmentIR))
                for s in self.segments
            )
        ):
            raise invalid_contour(
                "Expected a closed contour with sufficient ordered vertices."
                if self.closed
                else "Expected one connected open chain."
            )
        validate_position(self.position)
        if self.closed:
            if (
                len(self.vertices) == 2
                and all(isinstance(s, LineSegmentIR) for s in self.segments)
            ) or any(
                isinstance(s, TangentArcSegmentIR) for s in self.segments
            ):
                raise invalid_contour(
                    "Expected a closed contour with sufficient ordered vertices."
                )
            if any(v.name is None for v in self.vertices):
                raise invalid_contour("Expected a named closed contour vertex.")
        elif (
            self.position != (0, 0)
            or any(v.name is not None or v.radius is not None for v in self.vertices)
            or numeric_point(self.vertices[0].point)
            == numeric_point(self.vertices[-1].point)
        ):
            raise invalid_contour("Open chain must remain open.")
        names = [v.name for v in self.vertices if v.name is not None]
        if (
            len(set(names)) != len(names)
            or len({s.name for s in self.segments}) != len(self.segments)
        ):
            raise invalid_contour(
                "Duplicate contour name."
                if self.closed
                else "Duplicate open chain segment name."
            )
        for i, segment in enumerate(self.segments):
            vertex = self.vertices[i]
            end = self.vertices[(i + 1) % len(self.vertices)]
            if numeric_point(vertex.point) == numeric_point(end.point):
                raise invalid_contour(
                    "Zero-length contour edge."
                    if self.closed
                    else "Zero-length open chain segment."
                )
            if vertex.radius is not None and not (
                isinstance(self.segments[i - 1], LineSegmentIR)
                and isinstance(segment, LineSegmentIR)
            ):
                raise invalid_contour(
                    "Corner radius currently requires two straight segments."
                )
            if isinstance(segment, ArcThroughSegmentIR):
                validate_arc_points(vertex.point, end.point, segment.through)
            if isinstance(segment, TangentArcSegmentIR) and (
                i == 0
                or not isinstance(self.segments[i - 1], LineSegmentIR)
                or any(isinstance(v, ScalarIR) for v in end.point)
            ):
                raise invalid_contour(
                    "Tangent arc requires a preceding line and fixed endpoint."
                )
        all_names = self.segment_names()
        if len(set(all_names)) != len(all_names):
            raise invalid_contour("Generated fillet name collides with a segment.")

    @property
    def points(self) -> tuple[tuple[float | ScalarIR, float | ScalarIR], ...]:
        """Derive points from the original vertices, never store them twice."""
        return tuple(v.point for v in self.vertices)

    def is_profile_expression(self) -> bool:
        """Only closed paths describe material regions."""
        return self.closed

    def shared_vertex_index(self, first: str, second: str) -> int | None:
        """Resolve authored connectivity, never coordinate coincidence or BRep."""
        matches = [
            i
            for i, segment in enumerate(self.segments)
            if (self.closed or i > 0)
            and {self.segments[i - 1].name, segment.name} == {first, second}
        ]
        return matches[0] if first != second and len(matches) == 1 else None

    def segment_names(self) -> tuple[str, ...]:
        """Return boundary names including intended fillet arcs."""
        names: list[str] = []
        for i, segment in enumerate(self.segments):
            vertex = self.vertices[i]
            if vertex.radius is not None:
                names.append(f"fillet_{vertex.name}")
            names.append(segment.name)
        return tuple(names)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct a closed path at an absolute local position."""
        if not self.closed:
            raise invalid_contour("Open chain cannot be repositioned.")
        return replace(self, position=position)

    def reflected(self, sx: int, sy: int) -> Self:
        """Calculate reflected closed coordinates without freezing parameters."""
        if not self.closed:
            raise invalid_contour("Expected a closed contour.")

        def point(
            value: tuple[float | ScalarIR, float | ScalarIR],
        ) -> tuple[float | ScalarIR, float | ScalarIR]:
            return scale_scalar(value[0], sx), scale_scalar(value[1], sy)

        return replace(
            self,
            vertices=tuple(replace(v, point=point(v.point)) for v in self.vertices),
            segments=tuple(
                replace(s, through=point(s.through))
                if isinstance(s, ArcThroughSegmentIR)
                else s
                for s in self.segments
            ),
            position=point(self.position),
        )

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Expose original coordinates and segment seeds, excluding fillets."""
        if any(vertex.radius is not None for vertex in self.vertices):
            raise invalid_solver_seed(
                "Generated corner fillets are not yet related seeds."
            )
        return (
            *(self.position if self.closed else ()),
            *(value for vertex in self.vertices for value in vertex.point),
            *(
                value
                for segment in self.segments
                for value in segment.solver_seed_values()
            ),
        )

    def to_dict(self) -> dict[str, object]:
        """Keep connectivity tags while serializing only the original geometry."""
        if not self.closed:
            return {
                "type": "open_chain",
                "points": [[dimension_dict(v) for v in point] for point in self.points],
                "segments": [s.to_dict() for s in self.segments],
            }
        return {
            "type": "contour",
            "vertices": [v.to_dict() for v in self.vertices],
            "segments": [s.to_dict() for s in self.segments],
            "position": [dimension_dict(value) for value in self.position],
        }
