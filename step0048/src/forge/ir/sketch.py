"""Immutable authored 2D entities and their sketch owner."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.scalar import ScalarIR, scalar_value
from forge.ir.sketch_pattern import (
    CircularPatternIR,
    RectangularPatternIR,
    SketchMirrorIR,
    SketchOperationIR,
)
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from forge.ir.shape import Face, Reference


class ProfileIR:
    """Base for immutable planar material expressions."""

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored expression."""
        raise NotImplementedError


@dataclass(frozen=True)
class Rectangle2DIR(ProfileIR):
    """Centered rectangle in sketch-local coordinates."""

    length: float | ScalarIR
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(
            self, "length", positive_scalar_dimension(self.length, "length")
        )
        object.__setattr__(
            self, "width", positive_scalar_dimension(self.width, "width")
        )
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "rectangle2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "position": [dimension_dict(value) for value in self.position],
        }


@dataclass(frozen=True)
class Circle2DIR(ProfileIR):
    """Circle in sketch-local coordinates."""

    diameter: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate dimensions and location."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "diameter")
        )
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry."""
        return {
            "type": "circle2d",
            "diameter": dimension_dict(self.diameter),
            "position": [dimension_dict(value) for value in self.position],
        }


@dataclass(frozen=True)
class RoundedRectangle2DIR(ProfileIR):
    """Centered rectangle with four equal exact corner radii."""

    length: float | ScalarIR
    width: float | ScalarIR
    radius: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate positive dimensions and a nondegenerate corner radius."""
        for name in ("length", "width", "radius"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if 2 * scalar_value(self.radius) >= min(
            scalar_value(self.length), scalar_value(self.width)
        ):
            raise _invalid_contour("Radius must be less than half the shorter side.")
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Retain the native rounded-rectangle design intent."""
        return {
            "type": "rounded_rectangle2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "radius": dimension_dict(self.radius),
            "position": [dimension_dict(value) for value in self.position],
        }


@dataclass(frozen=True)
class Ellipse2DIR(ProfileIR):
    """Centered exact ellipse with independent local X/Y diameters."""

    length: float | ScalarIR
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate a noncircular ellipse and its local position."""
        for name in ("length", "width"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if scalar_value(self.length) == scalar_value(self.width):
            raise _invalid_contour("Use Circle2D for equal ellipse dimensions.")
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Retain authored X and Y dimensions, independent of major axis."""
        return {
            "type": "ellipse2d",
            "length": dimension_dict(self.length),
            "width": dimension_dict(self.width),
            "position": [dimension_dict(value) for value in self.position],
        }


@dataclass(frozen=True)
class RegularPolygon2DIR(ProfileIR):
    """Regular polygon with an unambiguous opposite-side or corner dimension."""

    sides: int
    across_flats: float | ScalarIR | None
    across_corners: float | ScalarIR | None
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Require one positive size and a fixed even side count."""
        if type(self.sides) is not int or not 4 <= self.sides <= 200 or self.sides % 2:
            raise _invalid_contour("Expected an even side count from 4 to 200.")
        if (self.across_flats is None) == (self.across_corners is None):
            raise _invalid_contour("Specify exactly one polygon size.")
        for name in ("across_flats", "across_corners"):
            value = getattr(self, name)
            if value is not None:
                object.__setattr__(self, name, positive_scalar_dimension(value, name))
        _validate_position(self.position)

    def to_dict(self) -> dict[str, object]:
        """Keep the original chosen dimensional convention."""
        return {
            "type": "regular_polygon2d",
            "sides": self.sides,
            "across_flats": (
                None if self.across_flats is None else dimension_dict(self.across_flats)
            ),
            "across_corners": (
                None
                if self.across_corners is None
                else dimension_dict(self.across_corners)
            ),
            "position": [dimension_dict(value) for value in self.position],
        }


@dataclass(frozen=True)
class ContourVertexIR:
    """One theoretical vertex of an authored contour."""

    point: tuple[float | ScalarIR, float | ScalarIR]
    name: str
    radius: float | ScalarIR | None = None

    def __post_init__(self) -> None:
        """Validate local coordinates and semantic identity."""
        _validate_position(self.point)
        _validate_label(self.name)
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
        _validate_label(self.name)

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
        _validate_label(self.name)
        _validate_position(self.through)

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
            raise _invalid_contour(
                "Expected a closed contour with sufficient ordered vertices."
            )
        for names in (
            tuple(v.name for v in self.vertices),
            tuple(s.name for s in self.segments),
        ):
            if len(set(names)) != len(names):
                raise _invalid_contour("Duplicate contour name.")
        if any(
            _numeric_point(vertex.point)
            == _numeric_point(self.vertices[(i + 1) % len(self.vertices)].point)
            for i, vertex in enumerate(self.vertices)
        ):
            raise _invalid_contour("Zero-length contour edge.")
        for i, (vertex, segment) in enumerate(
            zip(self.vertices, self.segments, strict=True)
        ):
            if vertex.radius is not None and not (
                isinstance(self.segments[i - 1], LineSegmentIR)
                and isinstance(segment, LineSegmentIR)
            ):
                raise _invalid_contour(
                    "Corner radius currently requires two straight segments."
                )
            if isinstance(segment, ArcThroughSegmentIR):
                end = _numeric_point(self.vertices[(i + 1) % len(self.vertices)].point)
                start = _numeric_point(vertex.point)
                through = _numeric_point(segment.through)
                if through in (start, end):
                    raise _invalid_contour(
                        "Arc through point must differ from its endpoints."
                    )
                x, y = start
                ex, ey = end
                tx, ty = through
                if (ex - x) * (ty - y) == (ey - y) * (tx - x):
                    raise _invalid_contour("Arc points must not be collinear.")
        all_names = self.segment_names()
        if len(set(all_names)) != len(all_names):
            raise _invalid_contour("Generated fillet name collides with a segment.")
        _validate_position(self.position)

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


@dataclass(frozen=True)
class Boolean2DIR(ProfileIR):
    """Planar set operation, distinct from a collection of sketch contours."""

    operation: str
    left: ProfileIR
    right: ProfileIR

    def __post_init__(self) -> None:
        """Reject invalid operations and non-planar operands."""
        if self.operation not in {"join", "cut", "intersect"} or not all(
            isinstance(operand, ProfileIR) for operand in (self.left, self.right)
        ):
            raise ForgeError(
                "INVALID_BOOLEAN", "Expected two planar profiles.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Preserve both operands and the authored operation."""
        return {
            "type": "boolean2d",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


@dataclass(frozen=True)
class ProfileMoveIR(ProfileIR):
    """Translate a planar expression without changing either operand."""

    source: ProfileIR
    offset: tuple[float | ScalarIR, float | ScalarIR]

    def __post_init__(self) -> None:
        """Validate local displacement."""
        _validate_position(self.offset)

    def to_dict(self) -> dict[str, object]:
        """Serialize the independent placement."""
        return {
            "type": "profile_move",
            "source": self.source.to_dict(),
            "offset": [dimension_dict(value) for value in self.offset],
        }


@dataclass(frozen=True)
class StraightSlot2DIR(ProfileIR):
    """Native straight slot with authored measurement convention."""

    construction: Literal["center_to_center", "overall", "center_point"]
    p0: tuple[float | ScalarIR, float | ScalarIR]
    p1: tuple[float | ScalarIR, float | ScalarIR]
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate points, width and nondegenerate material boundary."""
        if self.construction not in ("center_to_center", "overall", "center_point"):
            raise _invalid_contour("Unknown straight slot construction.")
        _validate_position(self.p0)
        _validate_position(self.p1)
        _validate_position(self.position)
        object.__setattr__(
            self, "width", positive_scalar_dimension(self.width, "width")
        )
        x0, y0 = (scalar_value(v) for v in self.p0)
        x1, y1 = (scalar_value(v) for v in self.p1)
        length = math.hypot(x1 - x0, y1 - y0)
        if length == 0 or (
            self.construction == "overall" and length <= scalar_value(self.width)
        ):
            raise _invalid_contour("Degenerate slot or overall length not above width.")

    def to_dict(self) -> dict[str, object]:
        """Retain the two authored points and their measurement convention."""
        return {
            "type": "straight_slot2d",
            "construction": self.construction,
            "p0": [dimension_dict(v) for v in self.p0],
            "p1": [dimension_dict(v) for v in self.p1],
            "width": dimension_dict(self.width),
            "position": [dimension_dict(v) for v in self.position],
        }


SketchEntityIR = (
    Rectangle2DIR
    | Circle2DIR
    | ContourIR
    | RoundedRectangle2DIR
    | Ellipse2DIR
    | RegularPolygon2DIR
    | StraightSlot2DIR
)


@dataclass(frozen=True)
class SketchIR:
    """One named sketch containing ordered authored entities.

    Entity identity is its index within this immutable owner.
    """

    name: str
    plane: Plane | Reference | Face
    entities: tuple[SketchEntityIR, ...]
    patterns: tuple[SketchOperationIR, ...] = ()

    def __post_init__(self) -> None:
        """Validate sketch metadata and immutable entity collection."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_SKETCH", "Expected a sketch name.", "model_definition"
            )
        from forge.ir.shape import Face, Reference

        if not isinstance(self.plane, (Plane, Reference, Face)):
            raise ForgeError(
                "INVALID_SKETCH",
                "Expected a Plane, object datum or Face.",
                "model_definition",
            )
        if not isinstance(self.entities, tuple) or not all(
            isinstance(entity, SketchEntityIR) for entity in self.entities
        ):
            raise ForgeError(
                "INVALID_SKETCH", "Expected typed entities.", "model_definition"
            )

        if not isinstance(self.patterns, tuple):
            raise ForgeError(
                "INVALID_SKETCH_PATTERN",
                "Expected immutable operations.",
                "model_definition",
            )
        for index, pattern in enumerate(self.patterns):
            if not isinstance(
                pattern, (RectangularPatternIR, CircularPatternIR, SketchMirrorIR)
            ):
                raise ForgeError(
                    "INVALID_SKETCH_PATTERN",
                    "Expected typed pattern.",
                    "model_definition",
                )
            limit = index if pattern.source.pattern else len(self.entities)
            if pattern.source.index >= limit:
                raise ForgeError(
                    "INVALID_SKETCH_PATTERN",
                    "Pattern source must precede operation.",
                    "model_definition",
                )
            if isinstance(pattern, RectangularPatternIR) and pattern.suppress:
                if pattern.source.pattern or not isinstance(
                    self.entities[pattern.source.index], Circle2DIR
                ):
                    raise ForgeError(
                        "INVALID_SKETCH_PATTERN",
                        "Suppression currently requires one circle seed.",
                        "model_definition",
                    )
            if pattern.source.pattern:
                source = self.patterns[pattern.source.index]
                if isinstance(source, RectangularPatternIR) and source.suppress:
                    raise ForgeError(
                        "INVALID_SKETCH_PATTERN",
                        "Copying a suppressed grid is not yet supported.",
                        "model_definition",
                    )

    def to_dict(self) -> dict[str, object]:
        """Serialize independently of any solid or extrusion."""
        from forge.ir.shape import Face

        plane: str | dict[str, object]
        if isinstance(self.plane, Plane):
            plane = self.plane.value
        elif isinstance(self.plane, Face):
            plane = {
                "type": "face",
                "owner": self.plane.owner.to_dict(),
                "selector": self.plane.selector.value,
            }
        else:
            plane = {"type": "datum", **self.plane.to_dict()}
        result: dict[str, object] = {
            "type": "sketch",
            "name": self.name,
            "plane": plane,
            "entities": [entity.to_dict() for entity in self.entities],
        }
        if self.patterns:
            result["patterns"] = [pattern.to_dict() for pattern in self.patterns]
        return result


def _numeric_point(
    point: tuple[float | ScalarIR, float | ScalarIR],
) -> tuple[float, float]:
    return scalar_value(point[0]), scalar_value(point[1])


def _validate_position(
    position: tuple[float | ScalarIR, float | ScalarIR],
) -> None:
    if (
        not isinstance(position, tuple)
        or len(position) != 2
        or not all(
            isinstance(value, (int, float, ScalarIR))
            and not isinstance(value, bool)
            and math.isfinite(scalar_value(value))
            for value in position
        )
    ):
        raise ForgeError(
            "INVALID_TRANSLATION", "Expected finite XY position.", "model_definition"
        )


def _validate_label(name: str) -> None:
    if not isinstance(name, str) or not name.strip():
        raise _invalid_contour("Expected a nonempty contour name.")


def _invalid_contour(message: str) -> ForgeError:
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
