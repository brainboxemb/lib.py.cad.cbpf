"""Backend-neutral extrusion and independently authored extent."""

import math
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, add_xyz, scale_xyz
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.operations.history import OperandReference, Shape3DOperationIR
from cbpf.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
    ProfileSelectionIR,
)
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value, scale_scalar
from cbpf.ir.sketch import (
    Circle2DIR,
    Rectangle2DIR,
    RoundedRectangle2DIR,
    SketchIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.frame import XYZ, Frame, dot
from cbpf.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from cbpf.ir.shape import Shape3DIR


@dataclass(frozen=True)
class ToObjectIR:
    """An associative plane termination and its signed travel offset."""

    reference: Plane | ConstructionPlaneIR
    offset: ScalarValue = 0

    def __post_init__(self) -> None:
        """Validate the reference and independently authored offset."""
        if not isinstance(self.reference, (Plane, ConstructionPlaneIR)):
            raise _invalid()
        if not _finite_scalar(self.offset):
            raise _invalid()

    def to_dict(self) -> dict[str, object]:
        """Serialize the reference without reducing it to a distance."""
        return {
            "type": "to_object",
            "reference": (
                self.reference.value
                if isinstance(self.reference, Plane)
                else self.reference.to_dict()
            ),
            "offset": dimension_dict(self.offset),
        }


ExtentSideIR = ScalarValue | ToObjectIR | None


@dataclass(frozen=True)
class ExtrudeIR(Shape3DOperationIR):
    """One solid extrusion from an immutable sketch or planar expression."""

    def has_associative_datum(self) -> bool:
        """Keep the existing authored extrusion reference eligibility."""
        return True

    def associative_datum(
        self, owner: "Shape3DIR", normal: XYZ
    ) -> tuple[ScalarXYZ, Frame] | None:
        """Resolve the supported authored cardinal extent in owner coordinates."""
        if self.is_unbounded or self.has_reference_extent:
            return None
        origin: ScalarXYZ = owner.position
        if isinstance(self.source, SketchIR):
            source_origin, sketch_frame = self.source.associative_frame()
            origin = add_xyz(origin, source_origin)
        else:
            sketch_frame = Frame()
        axis = sketch_frame.z
        projection = dot(normal, axis)
        if abs(projection) == 1:
            lower, upper = self.authored_interval()
            extent = upper if projection > 0 else lower
            point = add_xyz(origin, scale_xyz(extent, axis, snap=False))
        elif projection == 0 and (
            abs(dot(normal, sketch_frame.x)) == 1
            or abs(dot(normal, sketch_frame.y)) == 1
        ):
            extent = self.profile_side_extent(sketch_frame, normal)
            point = add_xyz(origin, scale_xyz(extent, normal, snap=False))
        else:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Oblique profile support is not qualified.",
                "model_definition",
            )
        return point, Frame().cardinal(normal)

    def allows_join_operand_reference(self) -> bool:
        """Retain this family's existing independent join-reference eligibility."""
        return True

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact profile and authored termination references."""
        result = [OperandReference("profile", self.source)]
        if self.profiles is not None:
            result.append(OperandReference("selection", self.profiles))
        if self.from_object is not None:
            result.append(OperandReference("start", self.from_object))
        if isinstance(self.distance, tuple):
            result.extend(
                OperandReference("termination", side.reference)
                for side in self.distance
                if isinstance(side, ToObjectIR)
            )
        return tuple(result)

    source: SketchIR | Shape2DIR
    distance: ScalarValue | tuple[ExtentSideIR, ExtentSideIR] | None
    direction: Direction | None = None
    through_all: bool = False
    profiles: ProfileSelectionIR | None = None
    taper_deg: float | ScalarIR = field(default=0, metadata={"unit_role": "deg"})
    start_offset: ScalarValue = 0
    from_object: Plane | ConstructionPlaneIR | None = None
    to_next: bool = False

    def __post_init__(self) -> None:
        """Validate source and preserve scalar, symmetric or interval intent."""
        if not isinstance(self.source, (SketchIR, Shape2DIR)):
            raise ForgeError(
                "INVALID_EXTRUDE", "Expected planar source.", "model_definition"
            )
        if (
            isinstance(self.source, Shape2DIR)
            and not self.source.is_profile_expression()
        ) or (isinstance(self.source, SketchIR) and self.source.open_chain is not None):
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
                profile = profile.entity_geometry(0)
            if (
                not isinstance(profile, (Rectangle2DIR, Circle2DIR))
                or self.profiles is not None
                or self.has_extended_extent
                or self.through_all
                or self.direction is Direction.BOTH
                or isinstance(self.distance, tuple)
                or (
                    isinstance(self.distance, ScalarIR) and self.distance.evaluate() < 0
                )
            ):
                raise _invalid_taper()
        if (
            type(self.through_all) is not bool
            or type(self.to_next) is not bool
            or not _finite_scalar(self.start_offset)
            or (
                self.from_object is not None
                and not isinstance(self.from_object, (Plane, ConstructionPlaneIR))
            )
        ):
            raise _invalid()
        if self.has_extended_extent and not isinstance(self.source, SketchIR):
            if self.is_unbounded or self.has_reference_extent or self.start_offset != 0:
                raise _invalid()
        if self.through_all:
            from cbpf.ir.shape import Face, Reference

            if (
                self.distance is not None
                or self.direction is not None
                or self.to_next
                or self.start_offset != 0
                or self.from_object is not None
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
        if self.to_next:
            if (
                self.distance is not None
                or self.direction is Direction.BOTH
                or self.start_offset != 0
                or self.from_object is not None
            ):
                raise _invalid()
            return
        if isinstance(self.distance, tuple):
            if len(self.distance) != 2 or self.direction is not None:
                raise _invalid()
            lower, upper = self.distance
            if (self.start_offset != 0 or self.from_object is not None) and any(
                side is None or isinstance(side, ToObjectIR) for side in self.distance
            ):
                raise _invalid()
            for side, sign in ((lower, -1), (upper, 1)):
                if side is None or isinstance(side, ToObjectIR):
                    continue
                if not _finite_scalar(side) or sign * scalar_value(side) < 0:
                    raise _invalid()
            if (
                isinstance(lower, (int, float, ScalarIR))
                and isinstance(upper, (int, float, ScalarIR))
                and scalar_value(lower) >= scalar_value(upper)
            ):
                raise _invalid()
            if self.is_unbounded:
                from cbpf.ir.shape import Face, Reference

                if (
                    not isinstance(self.source, SketchIR)
                    or not isinstance(self.source.plane, (Face, Reference))
                    or (
                        isinstance(self.source.plane, Reference)
                        and self.source.plane.name in {"origin", "center"}
                    )
                    or self.start_offset != 0
                    or self.from_object is not None
                ):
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

    @property
    def is_unbounded(self) -> bool:
        """Whether this tool needs an exact subtraction receiver."""
        return self.through_all or (
            isinstance(self.distance, tuple)
            and any(side is None for side in self.distance)
        )

    @property
    def has_reference_extent(self) -> bool:
        """Whether actual bounds depend on geometry rather than scalar lengths."""
        return (
            self.to_next
            or self.from_object is not None
            or (
                isinstance(self.distance, tuple)
                and any(isinstance(side, ToObjectIR) for side in self.distance)
            )
        )

    @property
    def has_extended_extent(self) -> bool:
        """Identify new modes requiring explicitly qualified consumers."""
        return (
            self.has_reference_extent
            or self.start_offset != 0
            or (
                isinstance(self.distance, tuple)
                and any(
                    side is None or isinstance(side, (ScalarIR, ToObjectIR))
                    for side in self.distance
                )
            )
        )

    def bounds(self) -> tuple[float, float]:
        """Resolve signed extent along the sketch normal for numeric inspection."""
        lower, upper = self.authored_interval()
        return scalar_value(lower), scalar_value(upper)

    def authored_interval(self) -> tuple[ScalarValue, ScalarValue]:
        """Retain the signed authored extrusion interval."""
        if self.from_object is not None:
            raise _invalid()
        lower, upper = self.travel_interval()
        return (
            add_scalar(lower, self.start_offset),
            add_scalar(upper, self.start_offset),
        )

    def travel_interval(self) -> tuple[ScalarValue, ScalarValue]:
        """Retain finite endpoints relative to the selected start."""
        distance = self.distance
        if self.is_unbounded or self.to_next or distance is None:
            raise _invalid()
        if isinstance(distance, tuple):
            lower, upper = distance
            if not isinstance(lower, (int, float, ScalarIR)) or not isinstance(
                upper, (int, float, ScalarIR)
            ):
                raise _invalid()
            return lower, upper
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
            profile = source.entity_geometry(0)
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
                [_side_dict(side) for side in self.distance]
                if isinstance(self.distance, tuple)
                else dimension_dict(self.distance)
                if isinstance(self.distance, ScalarIR)
                else self.distance
            ),
            "direction": self.direction.value if self.direction is not None else None,
        }
        if self.through_all:
            result["through_all"] = True
        if self.start_offset != 0:
            result["start_offset"] = dimension_dict(self.start_offset)
        if self.from_object is not None:
            result["from_object"] = (
                self.from_object.value
                if isinstance(self.from_object, Plane)
                else self.from_object.to_dict()
            )
        if self.to_next:
            result["to_next"] = True
        if self.profiles is not None:
            result["profiles"] = self.profiles.to_dict()
        if self.taper_deg != 0:
            result["taper_deg"] = dimension_dict(self.taper_deg)
        return result


def _side_dict(side: ExtentSideIR) -> object:
    if isinstance(side, ToObjectIR):
        return side.to_dict()
    return None if side is None else dimension_dict(side)


def _finite_scalar(value: object) -> bool:
    return _finite(value.evaluate() if isinstance(value, ScalarIR) else value)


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
        "single finite one-sided rectangle or circle extrusion.",
        "model_definition",
    )


def _unsupported_side_datum() -> ForgeError:
    return ForgeError(
        "UNSUPPORTED_REFERENCE",
        "Side datums require exact unpatterned rectangle, rounded rectangle or circle extents.",
        "model_definition",
    )
