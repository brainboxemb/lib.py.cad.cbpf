"""Backend-neutral extrusion and independently authored extent."""

import math
from dataclasses import dataclass, field

from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
    ProfileSelectionIR,
)
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value, scale_scalar
from cbpf.ir.sketch import (
    Circle2DIR,
    ContourIR,
    LineSegmentIR,
    ProfileIR,
    Rectangle2DIR,
    RoundedRectangle2DIR,
    SketchIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.frame import XYZ, Frame, dot


@dataclass(frozen=True)
class ExtrudeIR:
    """One solid extrusion from an immutable sketch or planar expression."""

    source: SketchIR | ProfileIR
    distance: float | ScalarIR | tuple[float, float] | None
    direction: Direction | None = None
    through_all: bool = False
    profiles: ProfileSelectionIR | None = None
    taper_deg: float | ScalarIR = field(default=0, metadata={"unit_role": "deg"})

    def __post_init__(self) -> None:
        """Validate source and preserve scalar, symmetric or interval intent."""
        if not isinstance(self.source, (SketchIR, ProfileIR)):
            raise ForgeError(
                "INVALID_EXTRUDE", "Expected planar source.", "model_definition"
            )
        if isinstance(self.source, SketchIR) and self.source.open_chain is not None:
            raise ForgeError(
                "INVALID_EXTRUDE",
                "Open chain is not a closed profile.",
                "model_definition",
            )
        if self.profiles is not None:
            if not isinstance(self.source, SketchIR) or not isinstance(
                self.profiles, (PointProfileSelectionIR, PatternProfileSelectionIR)
            ):
                raise ForgeError(
                    "INVALID_PROFILE_SELECTION",
                    "Selection requires an explicit Sketch.",
                    "model_definition",
                )
            if isinstance(self.profiles, PatternProfileSelectionIR):
                self.profiles.selected_indices(self.source)
        taper = self.taper_deg
        angle = taper.evaluate() if isinstance(taper, ScalarIR) else taper
        if not _finite(angle) or abs(angle) >= 90:
            raise _invalid_taper()
        if isinstance(taper, ScalarIR) or angle != 0:
            profile = self.source
            if isinstance(profile, SketchIR):
                if (
                    profile.dimensions is not None
                    or profile.patterns
                    or len(profile.entities) != 1
                ):
                    raise _invalid_taper()
                profile = profile.entities[0]
            if (
                not _supports_taper(profile)
                or self.profiles is not None
                or self.through_all
                or self.direction is Direction.BOTH
                or isinstance(self.distance, tuple)
                or (
                    isinstance(self.distance, ScalarIR) and self.distance.evaluate() < 0
                )
            ):
                raise _invalid_taper()
        if type(self.through_all) is not bool:
            raise _invalid()
        if self.through_all:
            from cbpf.ir.shape import Face, Reference

            if (
                self.distance is not None
                or self.direction is not None
                or not isinstance(self.source, SketchIR)
                or not isinstance(self.source.plane, (Face, Reference))
                or (
                    isinstance(self.source.plane, Reference)
                    and self.source.plane.name in {"origin", "center"}
                )
            ):
                raise ForgeError(
                    "INVALID_EXTRUDE",
                    "Through-all requires a Face or cardinal datum sketch "
                    "without distance or dir.",
                    "model_definition",
                )
            return
        if self.direction is not None and not isinstance(self.direction, Direction):
            raise _invalid()
        if isinstance(self.distance, tuple):
            if (
                len(self.distance) != 2
                or self.direction is not None
                or not all(_finite(value) for value in self.distance)
            ):
                raise _invalid()
            lower, upper = self.distance
            if not lower <= 0 <= upper or lower >= upper:
                raise _invalid()
        elif isinstance(self.distance, ScalarIR):
            value = self.distance.evaluate()
            if (
                not _finite(value)
                or value == 0
                or (self.direction is not None and value < 0)
            ):
                raise _invalid()
        elif (
            self.distance is None
            or not _finite(self.distance)
            or self.distance == 0
            or (self.direction is not None and self.distance < 0)
        ):
            raise _invalid()

    def bounds(self) -> tuple[float, float]:
        """Resolve signed extent along the sketch normal for numeric inspection."""
        lower, upper = self.authored_interval()
        return scalar_value(lower), scalar_value(upper)

    def authored_interval(self) -> tuple[ScalarValue, ScalarValue]:
        """Retain the signed authored extrusion interval."""
        distance = self.distance
        if self.through_all or distance is None:
            raise _invalid()
        if isinstance(distance, tuple):
            return distance
        if self.direction is Direction.BOTH:
            return scale_scalar(distance, -0.5), scale_scalar(distance, 0.5)
        if self.direction is Direction.NEGATIVE:
            return scale_scalar(distance, -1), 0
        if scalar_value(distance) < 0:
            return distance, 0
        return 0, distance

    def profile_side_extent(self, sketch_frame: Frame, normal: XYZ) -> ScalarValue:
        """Resolve only exact side extrema of a single supported profile."""
        if self.taper_deg != 0:
            raise _unsupported_side_datum()
        source = self.source
        profile: object
        if isinstance(source, SketchIR):
            if (
                source.dimensions is not None
                or source.patterns
                or self.profiles is not None
                or len(source.entities) != 1
            ):
                raise _unsupported_side_datum()
            profile = source.entities[0]
        else:
            profile = source
        if isinstance(profile, (Rectangle2DIR, RoundedRectangle2DIR)):
            dimension = profile.length if dot(normal, sketch_frame.x) else profile.width
        elif isinstance(profile, Circle2DIR):
            dimension = profile.diameter
        else:
            raise _unsupported_side_datum()
        u, v = profile.position
        position = add_scalar(
            scale_scalar(u, dot(normal, sketch_frame.x)),
            scale_scalar(v, dot(normal, sketch_frame.y)),
        )
        return add_scalar(position, scale_scalar(dimension, 0.5))

    def to_dict(self) -> dict[str, object]:
        """Retain authored distance convention and source dependency."""
        result: dict[str, object] = {
            "type": "extrude",
            "source": self.source.to_dict(),
            "distance": (
                list(self.distance)
                if isinstance(self.distance, tuple)
                else dimension_dict(self.distance)
                if isinstance(self.distance, ScalarIR)
                else self.distance
            ),
            "direction": self.direction.value if self.direction is not None else None,
        }
        if self.through_all:
            result["through_all"] = True
        if self.profiles is not None:
            result["profiles"] = self.profiles.to_dict()
        if self.taper_deg != 0:
            result["taper_deg"] = dimension_dict(self.taper_deg)
        return result


def _supports_taper(profile: ProfileIR) -> bool:
    if isinstance(profile, (Rectangle2DIR, Circle2DIR)):
        return True
    return (
        isinstance(profile, ContourIR)
        and all(isinstance(segment, LineSegmentIR) for segment in profile.segments)
        and all(vertex.radius is None for vertex in profile.vertices)
    )


def _finite(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _invalid() -> ForgeError:
    return ForgeError(
        "INVALID_EXTRUDE",
        "Expected nonzero finite distance or ordered bounds spanning zero.",
        "model_definition",
    )


def _invalid_taper() -> ForgeError:
    return ForgeError(
        "INVALID_TAPER",
        "Expected finite taper strictly between -90 and 90 degrees on a "
        "single finite one-sided rectangle, circle or straight-sided contour extrusion.",
        "model_definition",
    )


def _unsupported_side_datum() -> ForgeError:
    return ForgeError(
        "UNSUPPORTED_REFERENCE",
        "Side datums require exact unpatterned rectangle, rounded rectangle or circle extents.",
        "model_definition",
    )
