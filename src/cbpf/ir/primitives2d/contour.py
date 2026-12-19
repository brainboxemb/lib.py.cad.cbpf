"""Ordered contours, vertices and exact segments."""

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
class ContourVertexIR:
    """One theoretical vertex of an authored contour."""

    point: tuple[float | ScalarIR, float | ScalarIR]
    name: str
    radius: float | ScalarIR | None = None

    def __post_init__(self) -> None:
        """Validate local coordinates and semantic identity."""
        validate_position(self.point)
        validate_label(self.name)
        if self.radius is not None:
            object.__setattr__(
                self, "radius", positive_scalar_dimension(self.radius, "radius")
            )

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored vertex."""
        result: dict[str, object] = {
            "point": [dimension_dict(value) for value in self.point],
            "name": self.name,
        }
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
class ContourIR(Entity2DIR):
    """One closed ordered contour, with names local to this owner."""

    vertices: tuple[ContourVertexIR, ...]
    segments: tuple[LineSegmentIR | ArcThroughSegmentIR, ...]
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate structure without implementing a planar kernel."""
        if (
            len(self.vertices) < 2
            or (
                len(self.vertices) == 2
                and all(isinstance(s, LineSegmentIR) for s in self.segments)
            )
            or len(self.vertices) != len(self.segments)
            or not all(isinstance(v, ContourVertexIR) for v in self.vertices)
            or not all(
                isinstance(s, (LineSegmentIR, ArcThroughSegmentIR))
                for s in self.segments
            )
        ):
            raise invalid_contour(
                "Expected a closed contour with sufficient ordered vertices."
            )
        for names in (
            tuple(v.name for v in self.vertices),
            tuple(s.name for s in self.segments),
        ):
            if len(set(names)) != len(names):
                raise invalid_contour("Duplicate contour name.")
        if any(
            numeric_point(vertex.point)
            == numeric_point(self.vertices[(i + 1) % len(self.vertices)].point)
            for i, vertex in enumerate(self.vertices)
        ):
            raise invalid_contour("Zero-length contour edge.")
        for i, (vertex, segment) in enumerate(
            zip(self.vertices, self.segments, strict=True)
        ):
            if vertex.radius is not None and not (
                isinstance(self.segments[i - 1], LineSegmentIR)
                and isinstance(segment, LineSegmentIR)
            ):
                raise invalid_contour(
                    "Corner radius currently requires two straight segments."
                )
            if isinstance(segment, ArcThroughSegmentIR):
                validate_arc_points(
                    vertex.point,
                    self.vertices[(i + 1) % len(self.vertices)].point,
                    segment.through,
                )
        all_names = self.segment_names()
        if len(set(all_names)) != len(all_names):
            raise invalid_contour("Generated fillet name collides with a segment.")
        validate_position(self.position)

    def shared_vertex_index(self, first: str, second: str) -> int | None:
        """Resolve authored connectivity, never coordinate coincidence or BRep."""
        matches = [
            i
            for i, segment in enumerate(self.segments)
            if {self.segments[i - 1].name, segment.name} == {first, second}
        ]
        return matches[0] if first != second and len(matches) == 1 else None

    def segment_names(self) -> tuple[str, ...]:
        """Return boundary names including intended fillet arcs."""
        names: list[str] = []
        for vertex, segment in zip(self.vertices, self.segments, strict=True):
            if vertex.radius is not None:
                names.append(f"fillet_{vertex.name}")
            names.append(segment.name)
        return tuple(names)

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def reflected(self, sx: int, sy: int) -> Self:
        """Calculate reflected local coordinates without freezing parameters."""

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
        """Expose original closed-path coordinates, excluding generated fillets."""
        if any(vertex.radius is not None for vertex in self.vertices):
            raise invalid_solver_seed(
                "Generated corner fillets are not yet related seeds."
            )
        return (
            *self.position,
            *(value for vertex in self.vertices for value in vertex.point),
            *(
                value
                for segment in self.segments
                for value in segment.solver_seed_values()
            ),
        )

    def to_dict(self) -> dict[str, object]:
        """Preserve authored topology, names and local placement."""
        return {
            "type": "contour",
            "vertices": [v.to_dict() for v in self.vertices],
            "segments": [s.to_dict() for s in self.segments],
            "position": [dimension_dict(value) for value in self.position],
        }
