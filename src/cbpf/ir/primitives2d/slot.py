"""Straight and curved slot intent and initial geometric invariants."""

import math
from dataclasses import dataclass, field, replace
from typing import Literal, Self

from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.primitives2d.profile import (
    SketchEntityIR,
    invalid_contour,
    numeric_point,
    validate_position,
)
from cbpf.ir.scalar import ScalarIR, scalar_value


@dataclass(frozen=True)
class StraightSlot2DIR(SketchEntityIR):
    """Native straight slot with authored measurement convention."""

    construction: Literal["center_to_center", "overall", "center_point"]
    p0: tuple[float | ScalarIR, float | ScalarIR]
    p1: tuple[float | ScalarIR, float | ScalarIR]
    width: float | ScalarIR
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate points, width and nondegenerate material boundary."""
        if self.construction not in ("center_to_center", "overall", "center_point"):
            raise invalid_contour("Unknown straight slot construction.")
        validate_position(self.p0)
        validate_position(self.p1)
        validate_position(self.position)
        object.__setattr__(
            self, "width", positive_scalar_dimension(self.width, "width")
        )
        x0, y0 = (scalar_value(v) for v in self.p0)
        x1, y1 = (scalar_value(v) for v in self.p1)
        length = math.hypot(x1 - x0, y1 - y0)
        if length == 0 or (
            self.construction == "overall" and length <= scalar_value(self.width)
        ):
            raise invalid_contour("Degenerate slot or overall length not above width.")

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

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


@dataclass(frozen=True)
class CurvedSlot2DIR(SketchEntityIR):
    """Preserve the authored centreline construction and width."""

    construction: Literal["arc_center", "arc_three_point"]
    start: tuple[float | ScalarIR, float | ScalarIR]
    width: float | ScalarIR
    center: tuple[float | ScalarIR, float | ScalarIR] | None = None
    through: tuple[float | ScalarIR, float | ScalarIR] | None = None
    end: tuple[float | ScalarIR, float | ScalarIR] | None = None
    sweep: float | ScalarIR | None = field(default=None, metadata={"unit_role": "deg"})
    position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

    def __post_init__(self) -> None:
        """Validate initial geometry without freezing authored expressions."""
        for point in (self.start, self.center, self.through, self.end, self.position):
            if point is not None:
                validate_position(point)
        object.__setattr__(
            self, "width", positive_scalar_dimension(self.width, "width")
        )
        radius, sweep = self.arc_geometry()
        width = scalar_value(self.width)
        if radius <= width / 2:
            raise invalid_contour("Curved slot inner radius must be positive.")
        if sweep > 180 and 2 * radius * math.sin(math.radians(sweep / 2)) <= width:
            raise invalid_contour("Curved slot end caps overlap.")

    def arc_geometry(self) -> tuple[float, float]:
        """Return initial centreline radius and unsigned sweep in degrees."""
        a = numeric_point(self.start)
        if self.construction == "arc_center":
            if self.center is None or (self.end is None) == (self.sweep is None):
                raise invalid_contour("Expected center and exactly one end or sweep.")
            c = numeric_point(self.center)
            radius = math.dist(a, c)
            if radius == 0:
                raise invalid_contour("Curved slot start equals center.")
            if self.sweep is not None:
                sweep = scalar_value(positive_scalar_dimension(self.sweep, "sweep"))
            else:
                assert self.end is not None
                b = numeric_point(self.end)
                if b == c:
                    raise invalid_contour("Curved slot end equals center.")
                sweep = _ccw_sweep(c, a, b)
        elif self.construction == "arc_three_point":
            if self.through is None or self.end is None:
                raise invalid_contour("Expected three centreline points.")
            b, d = numeric_point(self.through), numeric_point(self.end)
            bx, by = b[0] - a[0], b[1] - a[1]
            dx, dy = d[0] - a[0], d[1] - a[1]
            cross = 2 * (bx * dy - by * dx)
            if cross == 0:
                raise invalid_contour("Curved slot points must be noncollinear.")
            u, v = bx * bx + by * by, dx * dx + dy * dy
            c = (
                a[0] + (dy * u - by * v) / cross,
                a[1] + (bx * v - dx * u) / cross,
            )
            radius = math.dist(a, c)
            sweep = _ccw_sweep(c, a, d)
            if _ccw_sweep(c, a, b) > sweep:
                sweep = 360 - sweep
        else:
            raise invalid_contour("Unknown curved slot construction.")
        if not math.isfinite(radius) or not 0 < sweep < 360:
            raise invalid_contour("Expected finite radius and sweep between 0 and 360.")
        return radius, sweep

    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this entity with its existing validated constructor."""
        return replace(self, position=position)

    def to_dict(self) -> dict[str, object]:
        """Serialize authored points rather than computed solver seeds."""
        result: dict[str, object] = {
            "type": "curved_slot2d",
            "construction": self.construction,
            "start": [dimension_dict(v) for v in self.start],
            "width": dimension_dict(self.width),
            "position": [dimension_dict(v) for v in self.position],
        }
        for name, point in (
            ("center", self.center),
            ("through", self.through),
            ("end", self.end),
        ):
            if point is not None:
                result[name] = [dimension_dict(v) for v in point]
        if self.sweep is not None:
            result["sweep"] = dimension_dict(self.sweep)
        return result


def _ccw_sweep(
    center: tuple[float, float],
    start: tuple[float, float],
    end: tuple[float, float],
) -> float:
    a = math.atan2(start[1] - center[1], start[0] - center[0])
    b = math.atan2(end[1] - center[1], end[0] - center[0])
    return math.degrees((b - a) % math.tau)
