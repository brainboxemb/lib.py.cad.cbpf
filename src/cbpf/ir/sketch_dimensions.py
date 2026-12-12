"""Driving dimensions on explicitly declared solver seed geometry."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Literal

from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import ArcThroughSegmentIR, ContourIR, LineSegmentIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch_reference import (
    ProjectedCurveReferenceIR,
    SketchReferenceIR,
    endpoint_reference,
    resolve_sketch_reference,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from cbpf.ir.sketch import SketchIR


@dataclass(frozen=True)
class SketchLengthDimensionIR:
    """One driving straight length or circular size in millimeters."""

    target: SketchReferenceIR
    kind: Literal["length", "radius", "diameter"]
    value: ScalarValue = field(metadata={"unit_role": "mm"})

    def __post_init__(self) -> None:
        """Validate the kind and initial scalar domain."""
        if self.kind not in ("length", "radius", "diameter"):
            raise _invalid("Expected length, radius or diameter.")
        _curve(self.target)
        if _number(self.value) <= 0:
            raise _invalid("A driving size must be positive.")

    def to_dict(self) -> dict[str, object]:
        """Retain the typed scalar expression and relative address."""
        return {
            "kind": self.kind,
            "target": self.target.to_dict(),
            "value": dimension_dict(self.value),
        }


@dataclass(frozen=True)
class SketchAngleDimensionIR:
    """One driving line heading or signed nonclosed arc sweep in degrees."""

    target: SketchReferenceIR
    kind: Literal["angle", "sweep"]
    value: ScalarValue = field(metadata={"unit_role": "deg"})

    def __post_init__(self) -> None:
        """Validate the kind and initial scalar domain."""
        if self.kind not in ("angle", "sweep"):
            raise _invalid("Expected angle or sweep.")
        _curve(self.target)
        value = _number(self.value)
        if self.kind == "sweep" and not 0 < abs(value) < 360:
            raise _invalid("A signed arc sweep must be nonzero and below 360 degrees.")

    def to_dict(self) -> dict[str, object]:
        """Retain the signed scalar expression and relative address."""
        return {
            "kind": self.kind,
            "target": self.target.to_dict(),
            "value": dimension_dict(self.value),
        }


@dataclass(frozen=True)
class SketchCoordinateDimensionIR:
    """One driving positive local coordinate of an authored vertex."""

    target: SketchReferenceIR
    axis: Literal["x", "y"]
    value: ScalarValue = field(metadata={"unit_role": "mm"})
    kind: Literal["coordinate"] = field(default="coordinate", init=False)

    def __post_init__(self) -> None:
        """Require an original vertex, an explicit axis and a positive value."""
        if (
            not isinstance(self.target, SketchReferenceIR)
            or self.target.kind != "vertex"
        ):
            raise _invalid("A driving coordinate requires an authored vertex.")
        if self.axis not in ("x", "y"):
            raise _invalid("Expected local X or Y coordinate axis.")
        if _number(self.value) <= 0:
            raise _invalid("A driving coordinate must be positive in this scope.")

    def to_dict(self) -> dict[str, object]:
        """Retain the explicit coordinate component and driving expression."""
        return {
            "kind": self.kind,
            "target": self.target.to_dict(),
            "axis": self.axis,
            "value": dimension_dict(self.value),
        }


SketchDimensionIR = (
    SketchLengthDimensionIR | SketchAngleDimensionIR | SketchCoordinateDimensionIR
)


@dataclass(frozen=True)
class SketchGeometricConstraintIR:
    """One explicit geometric relationship between authored references."""

    kind: Literal[
        "horizontal",
        "vertical",
        "coincident",
        "parallel",
        "perpendicular",
        "equal",
        "tangent",
        "point_on_curve",
    ]
    operands: tuple[SketchReferenceIR | ProjectedCurveReferenceIR, ...]

    def __post_init__(self) -> None:
        """Reject unknown kinds, invalid arity and repeated addresses."""
        if self.kind not in (
            "horizontal",
            "vertical",
            "coincident",
            "parallel",
            "perpendicular",
            "equal",
            "tangent",
            "point_on_curve",
        ):
            raise _invalid("Unknown geometric constraint kind.")
        counts = (1, 2) if self.kind in ("horizontal", "vertical") else (2,)
        if (
            not isinstance(self.operands, tuple)
            or len(self.operands) not in counts
            or not all(
                isinstance(ref, (SketchReferenceIR, ProjectedCurveReferenceIR))
                for ref in self.operands
            )
            or len(set(self.operands)) != len(self.operands)
        ):
            raise _invalid("Expected distinct geometric constraint operands.")

    def validate(self, sketch: SketchIR) -> None:
        """Validate point and curve roles against the actual sketch owner."""
        if any(isinstance(ref, ProjectedCurveReferenceIR) for ref in self.operands):
            if self.kind != "point_on_curve" or len(self.operands) != 2:
                raise _invalid(
                    "Projected curves require a point-on-curve relationship."
                )
            point, projected = self.operands
            if (
                not isinstance(point, SketchReferenceIR)
                or point.kind not in ("vertex", "center")
                or not isinstance(projected, ProjectedCurveReferenceIR)
                or projected.index >= len(sketch.projections)
            ):
                raise _invalid(
                    "Expected an original point and an existing projected curve."
                )
            resolve_sketch_reference(sketch, point)
            return
        roles = []
        for ref in self.operands:
            if not isinstance(ref, SketchReferenceIR):
                raise _invalid("Expected an original sketch reference.")
            source = resolve_sketch_reference(sketch, ref)
            if ref.kind in ("vertex", "center", "origin"):
                roles.append("point")
            elif ref.kind == "curve":
                curve: object = source
                if (
                    isinstance(source, (ContourIR, OpenChainIR))
                    and ref.member is not None
                ):
                    curve = source.segments[ref.member]
                if isinstance(curve, LineSegmentIR):
                    roles.append("line")
                elif isinstance(curve, (Circle2DIR, ArcThroughSegmentIR)):
                    roles.append("round")
                else:
                    roles.append("unsupported")
            else:
                roles.append("unsupported")
        if self.kind in ("horizontal", "vertical"):
            valid = roles in (["line"], ["point", "point"])
        elif self.kind == "coincident":
            valid = roles == ["point", "point"]
        elif self.kind in ("parallel", "perpendicular"):
            valid = roles == ["line", "line"]
        elif self.kind == "point_on_curve":
            valid = roles in (["point", "line"], ["point", "round"])
        elif self.kind == "tangent":
            valid = roles in (["line", "round"], ["round", "line"], ["round", "round"])
            if valid:
                a, b = self.operands
                valid = (
                    isinstance(a, SketchReferenceIR)
                    and isinstance(b, SketchReferenceIR)
                    and _connected_curves(sketch, a, b)
                )
        else:
            valid = roles in (["line", "line"], ["round", "round"])
        if not valid:
            raise _invalid("Incompatible geometric constraint operands.")

    def to_dict(self) -> dict[str, object]:
        """Retain the ordered authored references."""
        return {"kind": self.kind, "operands": [ref.to_dict() for ref in self.operands]}


@dataclass(frozen=True)
class SketchDimensionsIR:
    """Explicit seed sources, point anchors and ordered driving dimensions.

    Source indices address the existing sketch entity tuple; None denotes
    its sole open chain. This initial internal slice admits only numeric
    seeds and no generated geometry. Coordinates remain seeds except at
    explicitly anchored points.
    """

    seed_sources: tuple[int | None, ...]
    anchors: tuple[SketchReferenceIR, ...]
    dimensions: tuple[SketchDimensionIR, ...]
    constraints: tuple[SketchGeometricConstraintIR, ...] = ()

    def validate(self, sketch: SketchIR) -> None:
        """Check exact local addresses, seed eligibility and independent kinds."""
        if (
            not isinstance(sketch.plane, Plane)
            or sketch.offset != 0
            or sketch.origin is not None
            or sketch.rotation is not None
            or sketch.patterns
        ):
            raise _invalid("Related sketch requires an unpatterned standard plane.")
        expected = (
            (None,)
            if sketch.open_chain is not None
            else tuple(range(len(sketch.entities)))
        )
        if (
            not isinstance(self.seed_sources, tuple)
            or not expected
            or self.seed_sources != expected
            or any(i is not None and type(i) is not int for i in self.seed_sources)
        ):
            raise _invalid("Explicitly declare every initial source as a numeric seed.")
        if sketch.open_chain is not None:
            _seed(sketch.open_chain)
        for entity in sketch.entities:
            _seed(entity)
        if not isinstance(self.constraints, tuple) or not all(
            isinstance(c, SketchGeometricConstraintIR) for c in self.constraints
        ):
            raise _invalid("Expected immutable geometric constraints.")
        seen_constraints: set[
            tuple[str, frozenset[SketchReferenceIR | ProjectedCurveReferenceIR]]
        ] = set()
        for constraint in self.constraints:
            constraint.validate(sketch)
            constraint_key = (constraint.kind, frozenset(constraint.operands))
            if constraint_key in seen_constraints:
                raise _invalid("Duplicate geometric constraint.")
            seen_constraints.add(constraint_key)
        if (
            not isinstance(self.anchors, tuple)
            or (not self.anchors and not self.constraints)
            or not all(isinstance(a, SketchReferenceIR) for a in self.anchors)
            or len(set(self.anchors)) != len(self.anchors)
        ):
            raise _invalid("Expected distinct explicit point anchors.")
        for anchor in self.anchors:
            if anchor.kind not in ("vertex", "center"):
                raise _invalid("An anchor must identify an authored point.")
            resolve_sketch_reference(sketch, anchor)
        if (
            not isinstance(self.dimensions, tuple)
            or (not self.dimensions and not self.constraints)
            or not all(isinstance(d, SketchDimensionIR) for d in self.dimensions)
        ):
            raise _invalid("Expected immutable driving dimensions.")
        seen: set[tuple[SketchReferenceIR, str]] = set()
        for dimension in self.dimensions:
            source = resolve_sketch_reference(sketch, dimension.target)
            if isinstance(dimension, SketchCoordinateDimensionIR):
                coordinate_key = (dimension.target, f"coordinate_{dimension.axis}")
                if coordinate_key in seen:
                    raise _invalid("Duplicate driving point coordinate.")
                seen.add(coordinate_key)
                continue
            member = dimension.target.member
            curve: object
            if isinstance(source, (ContourIR, OpenChainIR)) and member is not None:
                curve = source.segments[member]
            else:
                curve = source
            if (
                (
                    dimension.kind in ("length", "angle")
                    and not isinstance(curve, LineSegmentIR)
                )
                or (
                    dimension.kind in ("radius", "diameter")
                    and not isinstance(curve, (Circle2DIR, ArcThroughSegmentIR))
                )
                or (
                    dimension.kind == "sweep"
                    and not isinstance(curve, ArcThroughSegmentIR)
                )
            ):
                raise _invalid(
                    "Dimension kind is incompatible with its authored curve."
                )
            kind = (
                "circular_size"
                if dimension.kind in ("radius", "diameter")
                else dimension.kind
            )
            key = (dimension.target, kind)
            if key in seen:
                raise _invalid("Duplicate or conflicting driving dimensions.")
            seen.add(key)

    def to_dict(self) -> dict[str, object]:
        """Serialize seeds and relationships without engine identities."""
        result: dict[str, object] = {
            "seed_sources": list(self.seed_sources),
            "anchors": [anchor.to_dict() for anchor in self.anchors],
            "dimensions": [dimension.to_dict() for dimension in self.dimensions],
        }
        if self.constraints:
            result["constraints"] = [
                constraint.to_dict() for constraint in self.constraints
            ]
        return result


def _connected_curves(
    sketch: SketchIR, a: SketchReferenceIR, b: SketchReferenceIR
) -> bool:
    """Require one exact shared authored joint, not coincident seed coordinates."""
    source = resolve_sketch_reference(sketch, a)
    if a.entity != b.entity or not isinstance(source, (ContourIR, OpenChainIR)):
        return False
    first = {endpoint_reference(sketch, a, end=end) for end in (False, True)}
    second = {endpoint_reference(sketch, b, end=end) for end in (False, True)}
    return len(first & second) == 1


def _curve(target: SketchReferenceIR) -> None:
    if not isinstance(target, SketchReferenceIR) or target.kind != "curve":
        raise _invalid("A driving size or angle requires a curve reference.")


def _number(value: ScalarValue) -> float:
    actual = scalar_value(value)
    if type(actual) not in (int, float) or not math.isfinite(actual):
        raise _invalid("Expected a finite driving value.")
    return actual


def _seed(source: object) -> None:
    values: tuple[ScalarValue, ...]
    if isinstance(source, Circle2DIR):
        values = (*source.position, source.diameter)
    elif isinstance(source, ContourIR):
        if any(vertex.radius is not None for vertex in source.vertices):
            raise _invalid("Generated corner fillets are not yet related seeds.")
        values = (
            *source.position,
            *(value for vertex in source.vertices for value in vertex.point),
            *(
                value
                for segment in source.segments
                if isinstance(segment, ArcThroughSegmentIR)
                for value in segment.through
            ),
        )
    elif isinstance(source, OpenChainIR):
        if not all(
            isinstance(s, (LineSegmentIR, ArcThroughSegmentIR)) for s in source.segments
        ):
            raise _invalid("Related open chains require line or three-point arc seeds.")
        values = (
            *(value for point in source.points for value in point),
            *(
                value
                for segment in source.segments
                if isinstance(segment, ArcThroughSegmentIR)
                for value in segment.through
            ),
        )
    else:
        raise _invalid("Unsupported related sketch seed.")
    if any(type(value) not in (int, float) for value in values):
        raise _invalid("Symbolic geometry cannot be discarded as an initial seed.")


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_DIMENSION", message, "model_definition")
