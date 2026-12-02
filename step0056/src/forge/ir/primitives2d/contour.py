"""Ordered contours, vertices and exact segments."""

from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.primitives2d.profile import (
    ProfileIR,
    invalid_contour,
    numeric_point,
    validate_label,
    validate_position,
)
from forge.ir.scalar import ScalarIR
from forge.shared.diagnostics import ForgeError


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

    def to_dict(self) -> dict[str, object]:
        """Serialize exact arc intent, not a polyline approximation."""
        return {
            "type": "arc_three_point",
            "name": self.name,
            "through": [dimension_dict(value) for value in self.through],
        }


@dataclass(frozen=True)
class ContourIR(ProfileIR):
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
                end = numeric_point(self.vertices[(i + 1) % len(self.vertices)].point)
                start = numeric_point(vertex.point)
                through = numeric_point(segment.through)
                if through in (start, end):
                    raise invalid_contour(
                        "Arc through point must differ from its endpoints."
                    )
                x, y = start
                ex, ey = end
                tx, ty = through
                if (ex - x) * (ty - y) == (ey - y) * (tx - x):
                    raise invalid_contour("Arc points must not be collinear.")
        all_names = self.segment_names()
        if len(set(all_names)) != len(all_names):
            raise invalid_contour("Generated fillet name collides with a segment.")
        validate_position(self.position)

    def shared_vertex_index(self, first: str, second: str) -> int:
        """Resolve authored connectivity, never coordinate coincidence or BRep."""
        matches = [
            i
            for i, segment in enumerate(self.segments)
            if {self.segments[i - 1].name, segment.name} == {first, second}
        ]
        if first == second or len(matches) != 1:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected two distinct segments sharing one authored vertex.",
                "backend_translation",
            )
        return matches[0]

    def segment_names(self) -> tuple[str, ...]:
        """Return boundary names including intended fillet arcs."""
        names: list[str] = []
        for vertex, segment in zip(self.vertices, self.segments, strict=True):
            if vertex.radius is not None:
                names.append(f"fillet_{vertex.name}")
            names.append(segment.name)
        return tuple(names)

    def to_dict(self) -> dict[str, object]:
        """Preserve authored topology, names and local placement."""
        return {
            "type": "contour",
            "vertices": [v.to_dict() for v in self.vertices],
            "segments": [s.to_dict() for s in self.segments],
            "position": [dimension_dict(value) for value in self.position],
        }
