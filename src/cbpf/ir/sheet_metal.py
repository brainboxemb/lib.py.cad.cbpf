"""Native-independent sheet rules, creation and continuation history."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from cbpf.ir.coordinates import ScalarValue, coordinate
from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.operations.history import (
    OperandReference,
    Shape3DOperationIR,
    SourceContinuity,
)
from cbpf.ir.operations.origin import SourceOperationIR
from cbpf.ir.primitives2d.path import LineSegmentIR
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.ir.sketch import SketchIR, Text2DIR
from cbpf.ir.sketch_pattern import RectangularPatternIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges
from cbpf.shared.geometry.faces import CARDINAL_FACES
from cbpf.shared.geometry.frame import XYZ
from cbpf.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from cbpf.ir.extrude import ExtrudeIR
    from cbpf.ir.shape import BooleanIR, Shape3DIR

FixedPoint = tuple[float, float] | XYZ
FoldPoints = tuple[FixedPoint, FixedPoint]


@dataclass(frozen=True)
class SheetRuleIR:
    """One named sheet rule with associative manufacturing dimensions."""

    name: str
    thickness: ScalarValue
    bend_radius: ScalarValue
    k_factor: ScalarValue = field(default=0.5, metadata={"unit_role": ""})

    def __post_init__(self) -> None:
        """Keep exact scalar intent and the production positive rule domain."""
        if (
            not isinstance(self.name, str)
            or not self.name.strip()
            or len(self.name.strip().encode("utf-8")) > 128
        ):
            raise _invalid("Expected a nonempty sheet rule name.")
        object.__setattr__(self, "name", self.name.strip())
        for name in ("thickness", "bend_radius", "k_factor"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if scalar_value(self.k_factor) >= 1:
            raise _invalid("Sheet rule K-factor must be between zero and one.")

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored rule, not evaluated native rule state."""
        return {
            "name": self.name,
            "thickness": dimension_dict(self.thickness),
            "bend_radius": dimension_dict(self.bend_radius),
            "k_factor": dimension_dict(self.k_factor),
        }


@dataclass(frozen=True)
class SheetBaseIR(Shape3DOperationIR):
    """One closed sketch blank and its native sheet rule intent."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored profile and rule without duplicating them."""
        return (
            OperandReference("profile", self.blank),
            OperandReference("rule", self.rule),
        )

    blank: SketchIR
    rule: SheetRuleIR

    def __post_init__(self) -> None:
        """Enforce the existing production single closed XY blank contract."""
        if (
            not isinstance(self.blank, SketchIR)
            or self.blank.plane is not Plane.XY
            or self.blank.offset != 0
            or self.blank.origin is not None
            or self.blank.rotation is not None
            or self.blank.patterns
            or self.blank.open_path is not None
            or len(self.blank.entities) != 1
            or isinstance(self.blank.entity_geometry(0), Text2DIR)
        ):
            raise _invalid("Sheet base requires one standalone closed XY profile.")
        if not isinstance(self.rule, SheetRuleIR):
            raise _invalid("Expected a typed sheet rule.")

    def to_dict(self) -> dict[str, object]:
        """Preserve native sheet intent distinct from an ordinary extrusion."""
        return {
            "type": "sheet_base",
            "blank": self.blank.to_dict(),
            "rule": self.rule.to_dict(),
        }


@dataclass(frozen=True)
class SheetContourFlangeIR(Shape3DOperationIR):
    """Native sheet swept along a connected open sketch chain."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored guide and rule without duplicating them."""
        return (
            OperandReference("guide", self.contour),
            OperandReference("rule", self.rule),
        )

    contour: SketchIR
    rule: SheetRuleIR
    distance: ScalarValue
    flip: bool = False
    reverse: bool = False

    def __post_init__(self) -> None:
        """Validate the exact open contour and positive sweep distance."""
        if not isinstance(self.contour, SketchIR) or self.contour.open_path is None:
            raise _invalid("Contour flange requires one open sketch chain.")
        if not isinstance(self.rule, SheetRuleIR):
            raise _invalid("Expected a typed sheet rule.")
        object.__setattr__(
            self, "distance", positive_scalar_dimension(self.distance, "distance")
        )
        if not isinstance(self.flip, bool) or not isinstance(self.reverse, bool):
            raise _invalid("Expected boolean contour flange orientation.")

    def to_dict(self) -> dict[str, object]:
        """Serialize native-independent contour flange intent."""
        return {
            "type": "sheet_contour_flange",
            "contour": self.contour.to_dict(),
            "rule": self.rule.to_dict(),
            "distance": dimension_dict(self.distance),
            "flip": self.flip,
            "reverse": self.reverse,
        }


@dataclass(frozen=True)
class SheetFoldIR(SourceOperationIR):
    """Fold one existing sheet along an exact sketch line or fixed point pair."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact authored guide."""
        return (OperandReference("guide", self.line),)

    _source_continuity = SourceContinuity.RETAIN

    source: Shape3DIR
    line: SketchIR | FoldPoints
    angle: ScalarValue = field(default=90, metadata={"unit_role": "deg"})
    fixed: FixedPoint | None = None
    position: str = "centerline"
    flip: bool = False

    def __post_init__(self) -> None:
        """Validate one straight line, signed angle and persistent side intent."""
        _require_sheet(self.source)
        if isinstance(self.line, SketchIR):
            chain = self.line.open_path
            if (
                chain is None
                or len(chain.segments) != 1
                or not isinstance(chain.segments[0], LineSegmentIR)
            ):
                raise _invalid("Fold requires exactly one straight sketch line.")
        else:
            if not isinstance(self.line, (tuple, list)) or len(self.line) != 2:
                raise _invalid("Fold requires a sketch line or two fixed points.")
            start = _fixed_point(self.line[0])
            end = _fixed_point(self.line[1])
            if start == end:
                raise _invalid("Fold line points must be different.")
            object.__setattr__(self, "line", (start, end))
        if self.fixed is not None:
            object.__setattr__(self, "fixed", _fixed_point(self.fixed))
        object.__setattr__(self, "angle", _angle(self.angle))
        if self.position not in ("centerline", "start", "end", "mould"):
            raise _invalid("Expected centerline, start, end or mould fold position.")
        if not isinstance(self.flip, bool):
            raise _invalid("Expected boolean fold orientation.")

    def to_dict(self) -> dict[str, object]:
        """Serialize authored receiver and line without native identities."""
        return {
            "type": "sheet_fold",
            "source": self.source.to_dict(),
            "line": (
                self.line.to_dict()
                if isinstance(self.line, SketchIR)
                else [list(point) for point in self.line]
            ),
            "angle": dimension_dict(self.angle),
            "fixed": None if self.fixed is None else list(self.fixed),
            "position": self.position,
            "flip": self.flip,
        }


@dataclass(frozen=True)
class SheetEdgeFlangeIR(SourceOperationIR):
    """Add native flanges on authored edge picks of an existing sheet."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact authored selection."""
        return (OperandReference("selection", self.edges),)

    _source_continuity = SourceContinuity.RETAIN

    source: Shape3DIR
    edges: tuple[XYZ, ...] | Edges
    height: ScalarValue
    angle: ScalarValue = field(default=90, metadata={"unit_role": "deg"})
    height_from: str | None = None
    position: str | None = None
    flip: bool = False

    def __post_init__(self) -> None:
        """Retain authored edge intent and signed angle domain."""
        _require_sheet(self.source)
        object.__setattr__(self, "edges", _sheet_edges(self.edges))
        object.__setattr__(
            self, "height", positive_scalar_dimension(self.height, "height")
        )
        object.__setattr__(self, "angle", _angle(self.angle))
        if self.height_from not in (None, "outer", "inner", "tangent"):
            raise _invalid("Expected outer, inner or tangent flange height origin.")
        if self.position not in (
            None,
            "inside",
            "outside",
            "middle",
            "material_outside",
            "tangent",
        ):
            raise _invalid("Invalid sheet flange position.")
        if not isinstance(self.flip, bool):
            raise _invalid("Expected boolean flange orientation.")

    def to_dict(self) -> dict[str, object]:
        """Serialize the exact receiver and authored manufacturing dimensions."""
        return {
            "type": "sheet_edge_flange",
            "source": self.source.to_dict(),
            "edges": (
                self.edges.to_dict()
                if isinstance(self.edges, Edges)
                else [list(point) for point in self.edges]
            ),
            "height": dimension_dict(self.height),
            "angle": dimension_dict(self.angle),
            "height_from": self.height_from,
            "position": self.position,
            "flip": self.flip,
        }


@dataclass(frozen=True)
class SheetHemIR(SourceOperationIR):
    """Fold existing sheet edges back through 180 degrees."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact authored selection."""
        return (OperandReference("selection", self.edges),)

    _source_continuity = SourceContinuity.RETAIN

    source: Shape3DIR
    edges: tuple[XYZ, ...] | Edges
    length: ScalarValue
    gap: ScalarValue | None = None
    flip: bool = False

    def __post_init__(self) -> None:
        """Keep authored edge intent and positive associative dimensions."""
        _require_sheet(self.source)
        object.__setattr__(self, "edges", _sheet_edges(self.edges))
        object.__setattr__(
            self, "length", positive_scalar_dimension(self.length, "length")
        )
        if self.gap is not None:
            object.__setattr__(self, "gap", positive_scalar_dimension(self.gap, "gap"))
        if not isinstance(self.flip, bool):
            raise _invalid("Expected boolean hem orientation.")

    def to_dict(self) -> dict[str, object]:
        """Serialize authored receiver and hem intent."""
        return {
            "type": "sheet_hem",
            "source": self.source.to_dict(),
            "edges": (
                self.edges.to_dict()
                if isinstance(self.edges, Edges)
                else [list(point) for point in self.edges]
            ),
            "length": dimension_dict(self.length),
            "gap": None if self.gap is None else dimension_dict(self.gap),
            "flip": self.flip,
        }


@dataclass(frozen=True)
class SheetPathFlangeIR(SourceOperationIR):
    """A native flange along one completed line-only sketch chain."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the exact authored guide."""
        return (OperandReference("guide", self.path),)

    _source_continuity = SourceContinuity.RETAIN

    source: Shape3DIR
    edge: XYZ
    path: SketchIR
    radius: ScalarValue | None = None

    def __post_init__(self) -> None:
        """Validate fixed edge and the exact nonempty straight path."""
        _require_sheet(self.source)
        object.__setattr__(self, "edge", _fixed_point(self.edge, xyz=True))
        if (
            not isinstance(self.path, SketchIR)
            or self.path.open_path is None
            or not self.path.open_path.segments
            or any(
                not isinstance(segment, LineSegmentIR)
                for segment in self.path.open_path.segments
            )
        ):
            raise _invalid("Sheet path flange requires a finished line-only chain.")
        if self.radius is not None:
            object.__setattr__(
                self, "radius", positive_scalar_dimension(self.radius, "radius")
            )

    def to_dict(self) -> dict[str, object]:
        """Serialize the exact authored path without native curve identities."""
        return {
            "type": "sheet_path_flange",
            "source": self.source.to_dict(),
            "edge": list(self.edge),
            "path": self.path.to_dict(),
            "radius": None if self.radius is None else dimension_dict(self.radius),
        }


@dataclass(frozen=True)
class SheetPerforateIR(SourceOperationIR):
    """Native manufacturing perforation intent, not physical Boolean holes."""

    _source_continuity = SourceContinuity.RETAIN

    source: Shape3DIR
    diameter: ScalarValue
    pitch: ScalarValue
    margin: ScalarValue | None = None
    pattern: str = "staggered"

    def __post_init__(self) -> None:
        """Preserve production's positive dimensions and pattern vocabulary."""
        _require_sheet(self.source)
        for name in ("diameter", "pitch"):
            object.__setattr__(
                self, name, positive_scalar_dimension(getattr(self, name), name)
            )
        if self.margin is not None:
            object.__setattr__(
                self, "margin", positive_scalar_dimension(self.margin, "margin")
            )
        if self.pattern not in ("staggered", "square"):
            raise _invalid("Sheet perforation pattern must be staggered or square.")

    def to_dict(self) -> dict[str, object]:
        """Serialize metadata intent without implying a physical cut."""
        return {
            "type": "sheet_perforate",
            "source": self.source.to_dict(),
            "diameter": dimension_dict(self.diameter),
            "pitch": dimension_dict(self.pitch),
            "margin": None if self.margin is None else dimension_dict(self.margin),
            "pattern": self.pattern,
        }


def valid_sheet_history(root: Shape3DIR) -> bool:
    """Recognize one unshifted sheet and qualified receiver-preserving history."""
    from cbpf.ir.primitives3d.hole import CounterboreIR, HoleIR
    from cbpf.ir.shape import BodyPatternIR, BooleanIR, Shape3DIR

    if not isinstance(root, Shape3DIR):
        return False
    current = root
    seen: set[int] = set()
    while True:
        if id(current) in seen or current.position != (0, 0, 0):
            return False
        seen.add(id(current))
        geometry = current.geometry
        if isinstance(geometry, (SheetBaseIR, SheetContourFlangeIR)):
            return True
        if isinstance(geometry, BodyPatternIR):
            if (
                geometry.kind != "rectangular"
                or not geometry.has_feature_source
                or len(geometry.operation_refs or ()) != 1
                or geometry.suppress
                or geometry.feature_source() is not geometry.source
                or not isinstance(geometry.source.geometry, BooleanIR)
                or not _is_flat_sheet_cut(geometry.source.geometry)
            ):
                return False
            current = geometry.source
        elif isinstance(geometry, BooleanIR):
            if not is_direct_sheet_cut(geometry):
                return False
            current = geometry.left
        elif isinstance(geometry, HoleIR):
            if geometry.options is not None and not isinstance(
                geometry.options, CounterboreIR
            ):
                return False
            current = geometry.source
        elif isinstance(
            geometry,
            (
                SheetFoldIR,
                SheetEdgeFlangeIR,
                SheetHemIR,
                SheetPathFlangeIR,
                SheetPerforateIR,
            ),
        ):
            current = geometry.source
        else:
            return False


def is_direct_sheet_cut(geometry: BooleanIR) -> bool:
    """Recognize ordinary receiver-preserving tools, not arbitrary CSG."""
    from cbpf.ir.extrude import ExtrudeIR
    from cbpf.ir.primitives3d.cylinder import CylinderIR

    tool = geometry.right
    cut = tool.geometry
    if (
        geometry.operation != "cut"
        or geometry.left.position != (0, 0, 0)
        or tool.name is not None
        or tool.feature_name is not None
        or tool.operation_name is not None
        or tool.material is not None
        or tool.appearance is not None
    ):
        return False
    if isinstance(cut, CylinderIR):
        return True
    if (
        tool.position != (0, 0, 0)
        or not isinstance(cut, ExtrudeIR)
        or cut.through_all
        or cut.has_extended_extent
        or cut.taper_deg != 0
        or cut.profiles is not None
        or not isinstance(cut.source, SketchIR)
    ):
        return False
    sketch = cut.source
    if not (
        isinstance(sketch.plane, Plane)
        and sketch.origin is None
        and sketch.rotation is None
        and sketch.open_path is None
        and bool(sketch.entities)
        and not any(
            isinstance(entity, Text2DIR) for entity in sketch.entity_geometries()
        )
    ):
        return False
    if not sketch.patterns:
        return True
    # Patterned direct cuts are qualified first on the original flat blank.
    # The existing sketch pattern and extrusion contracts own the counts.
    blank = _flat_sheet_base(geometry.left)
    if (
        blank is None
        or sketch.plane is not Plane.XY
        or not all(
            isinstance(pattern, RectangularPatternIR)
            and pattern.count2 == 1
            and pattern.source.kind == "entity"
            and not pattern.suppress
            for pattern in sketch.patterns
        )
    ):
        return False
    return _full_depth_cut(cut, sketch, blank)


def is_optional_sheet_cut(root: Shape3DIR) -> bool:
    """Bound a switch to an ordinary full-depth cut before forming the sheet."""
    from cbpf.ir.extrude import ExtrudeIR
    from cbpf.ir.shape import BooleanIR

    geometry = root.geometry
    if not isinstance(geometry, BooleanIR) or not is_direct_sheet_cut(geometry):
        return False
    blank = _flat_sheet_base(geometry.left)
    cut = geometry.right.geometry
    return (
        blank is not None
        and valid_sheet_history(geometry.left)
        and isinstance(cut, ExtrudeIR)
        and isinstance(cut.source, SketchIR)
        and cut.source.plane is Plane.XY
        and _full_depth_cut(cut, cut.source, blank)
    )


def _flat_sheet_base(root: Shape3DIR) -> SheetBaseIR | None:
    """Find the original blank through flat cuts, never through forming."""
    from cbpf.ir.shape import BooleanIR

    while root.position == (0, 0, 0):
        geometry = root.geometry
        if isinstance(geometry, SheetBaseIR):
            return geometry
        if not isinstance(geometry, BooleanIR) or geometry.operation != "cut":
            break
        root = geometry.left
    return None


def _full_depth_cut(cut: ExtrudeIR, sketch: SketchIR, blank: SheetBaseIR) -> bool:
    lower, upper = cut.authored_interval()
    thickness = scalar_value(blank.rule.thickness)
    return (
        scalar_value(sketch.offset) == thickness
        and scalar_value(upper) == 0
        and scalar_value(lower) <= -thickness
    )


def _is_flat_sheet_cut(geometry: BooleanIR) -> bool:
    """Bound the physical cut to one original flat blank and direct extrusion."""
    from cbpf.ir.extrude import ExtrudeIR

    blank = geometry.left.geometry
    tool = geometry.right
    cut = tool.geometry
    if (
        geometry.operation != "cut"
        or not isinstance(blank, SheetBaseIR)
        or geometry.left.position != (0, 0, 0)
        or tool.position != (0, 0, 0)
        or tool.name is not None
        or tool.feature_name is not None
        or tool.operation_name is not None
        or tool.material is not None
        or tool.appearance is not None
        or not isinstance(cut, ExtrudeIR)
        or cut.through_all
        or cut.has_extended_extent
        or cut.taper_deg != 0
        or cut.profiles is not None
        or not isinstance(cut.source, SketchIR)
    ):
        return False
    sketch = cut.source
    if (
        sketch.plane is not Plane.XY
        or sketch.origin is not None
        or sketch.rotation is not None
        or sketch.patterns
        or len(sketch.entities) < 2
        or any(isinstance(entity, Text2DIR) for entity in sketch.entity_geometries())
    ):
        return False
    lower, upper = cut.authored_interval()
    thickness = scalar_value(blank.rule.thickness)
    return (
        scalar_value(sketch.offset) == thickness
        and scalar_value(upper) == 0
        and scalar_value(lower) <= -thickness
    )


def _require_sheet(source: Shape3DIR) -> None:
    if not valid_sheet_history(source):
        raise _invalid("Sheet continuation requires existing sheet material.")


def _sheet_edges(edges: object) -> tuple[XYZ, ...] | Edges:
    if isinstance(edges, Edges):
        if not all(
            (
                member.kind == "pair"
                and all(face in CARDINAL_FACES for face in member.faces)
            )
            or (member.kind == "profile" and member.sides in ("top", "bottom"))
            for member in edges.constituents()
        ):
            raise _invalid(
                "Expected cardinal sheet edge pairs or explicit single-skin profiles."
            )
        return edges
    if not isinstance(edges, (list, tuple)) or not edges:
        raise _invalid(
            "Expected nonempty fixed XYZ picks or cardinal sheet edge pairs."
        )
    return tuple(_fixed_point(point, xyz=True) for point in edges)


def _fixed_point(point: object, *, xyz: bool = False) -> XYZ:
    if not isinstance(point, (list, tuple)) or len(point) not in (
        (3,) if xyz else (2, 3)
    ):
        raise _invalid(
            "Expected a fixed XYZ point."
            if xyz
            else "Expected a fixed XY or XYZ point."
        )
    try:
        return (
            coordinate(point[0], "x"),
            coordinate(point[1], "y"),
            coordinate(point[2], "z") if len(point) == 3 else 0,
        )
    except ForgeError as error:
        raise _invalid("Sheet picks must contain fixed finite numbers.") from error


def _angle(value: ScalarValue) -> ScalarValue:
    try:
        initial = coordinate(
            scalar_value(value) if isinstance(value, ScalarIR) else value, "angle"
        )
    except ForgeError as error:
        raise _invalid("Expected a finite sheet angle.") from error
    if initial == 0 or abs(initial) >= 180:
        raise _invalid("Sheet angle must be nonzero and below 180 degrees.")
    return value if isinstance(value, ScalarIR) else initial


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_SHEET_METAL", message, "model_definition")
