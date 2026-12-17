"""Immutable common geometry and placement contract."""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Literal

from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import (
    ScalarValue,
    ScalarXYZ,
    add_xyz,
    coordinate,
    negate_xyz,
    project_xyz,
    rotate_relative_point,
    rotate_vector,
    rotate_xyz,
    scalar_coordinates,
    scalar_rotation_angles,
    scale_xyz,
)
from cbpf.ir.dimensions import (
    dimension_dict,
    literal_dimension,
    positive_scalar_dimension,
)
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.operations.history import (
    Continuity,
    Lineage,
    MaterialUse,
    OperandCollection,
    OperandReference,
    OperationCollection,
    OperationIR,
    Relation,
    RestrictedMaterial,
    SourceContinuity,
    at_history_offset,
    can_name,
    can_suppress,
    is_pattern_source,
    legacy_pattern_history,
    lineage_of,
    resolve_operation_refs,
    restricted_material,
    restricted_origin,
)
from cbpf.ir.operations.origin import AuthoredOriginIR, SourceOperationIR
from cbpf.ir.pattern_quantities import (
    grid_origin_index,
    linear_row,
    pattern_counts,
    pattern_scalar,
    physical_reversal,
    validate_grid_indices,
)
from cbpf.ir.presentation import MaterialIR, rgb_color
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR, TorusIR
from cbpf.ir.primitives3d.hole import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    HoleIR,
    HoleThreadIR,
)
from cbpf.ir.primitives3d.plastic import PlasticIR
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.scalar import (
    ScalarIR,
    add_scalar,
    maximum_scalar,
    scalar_value,
    scale_length_by,
    scale_scalar,
)
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
)
from cbpf.ir.sketch import ContourIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Direction, Edges, Faces, Keep, Plane, Vector
from cbpf.shared.geometry.faces import CARDINAL_FACES
from cbpf.shared.geometry.frame import XYZ, Frame, add, dot, scale, sub
from cbpf.shared.geometry.plane import standard_frame
from cbpf.shared.geometry.rotation import rotation_matrix
from cbpf.shared.geometry.scale_pivot import ScalePivot

__all__ = [
    "AlignmentIR",
    "AttachmentIR",
    "BodyCopyIR",
    "BodyMirrorIR",
    "FeatureMirrorIR",
    "BodyMoveIR",
    "BodyPatternIR",
    "BodyRenameIR",
    "BodyRotateIR",
    "BooleanIR",
    "JointCutIR",
    "SplitIR",
    "SplitSideIR",
    "ScaleIR",
    "CounterboreIR",
    "CountersinkIR",
    "Depth",
    "DraftIR",
    "EdgeModifierIR",
    "ShellIR",
    "Face",
    "HoleIR",
    "PlasticIR",
    "HoleThreadIR",
    "PrimitiveIR",
    "Reference",
    "ScalarValue",
    "ScalarXYZ",
    "ShapeIR",
    "body_label",
]

PrimitiveIR = BoxIR | ConeIR | CylinderIR | SphereIR | TorusIR


@dataclass(frozen=True)
class ShapeIR:
    """One primitive or composite geometry with local XYZ position."""

    @property
    def producer(self) -> OperationIR:
        """Return the actual producing operation, including a partition role."""
        geometry = self.geometry
        if isinstance(geometry, SplitSideIR):
            return geometry.producer.producer
        return geometry

    @property
    def operations(self) -> OperationCollection:
        """Read the exact operation history of this material result."""
        return OperationCollection(self)

    geometry: (
        PrimitiveIR
        | ExtrudeIR
        | RevolveIR
        | LoftIR
        | SheetBaseIR
        | SheetContourFlangeIR
        | SheetFoldIR
        | SheetEdgeFlangeIR
        | SheetHemIR
        | SheetPathFlangeIR
        | SheetPerforateIR
        | BooleanIR
        | JointCutIR
        | SplitIR
        | SplitSideIR
        | ScaleIR
        | BodyMoveIR
        | BodyMirrorIR
        | FeatureMirrorIR
        | BodyCopyIR
        | BodyRenameIR
        | BodyPatternIR
        | EdgeModifierIR
        | ShellIR
        | DraftIR
        | HoleIR
        | PlasticIR
        | BodyRotateIR
        | AttachmentIR
        | AlignmentIR
    )
    position: tuple[float, float, float] = (0, 0, 0)
    anchor: Anchor | str = Anchor.CENTER
    name: str | None = None
    feature_name: str | None = None
    operation_name: str | None = None
    material: MaterialIR | None = None
    appearance: str | None = None
    feature_suppressed: bool = False

    def __post_init__(self) -> None:
        """Validate geometry and normalize placement."""
        if not isinstance(
            self.geometry,
            (
                PrimitiveIR,
                ExtrudeIR,
                RevolveIR,
                LoftIR,
                SheetBaseIR,
                SheetContourFlangeIR,
                SheetFoldIR,
                SheetEdgeFlangeIR,
                SheetHemIR,
                SheetPathFlangeIR,
                SheetPerforateIR,
                BooleanIR,
                JointCutIR,
                SplitIR,
                SplitSideIR,
                ScaleIR,
                BodyMoveIR,
                BodyMirrorIR,
                FeatureMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                ShellIR,
                DraftIR,
                HoleIR,
                PlasticIR,
                BodyRotateIR,
                AttachmentIR,
                AlignmentIR,
            ),
        ):
            raise ForgeError(
                "INVALID_GEOMETRY", "Expected typed geometry.", "model_definition"
            )
        restriction = restricted_material(self)
        if restriction in (
            RestrictedMaterial.RETAINED_SPLIT,
            RestrictedMaterial.COMPLETE_SPLIT,
        ) and (
            self.name is not None
            or self.feature_name is not None
            or self.operation_name is not None
            or self.material is not None
            or self.appearance is not None
            or self.feature_suppressed
            or self.position != (0, 0, 0)
        ):
            raise _split_result_reference()
        if (
            isinstance(self.geometry, (ScaleIR, BodyMoveIR, BodyRotateIR))
            and restriction is RestrictedMaterial.SCALED
            and (
                self.name != self.geometry.source.name
                or self.feature_name is not None
                or self.operation_name is not None
                or self.material is not None
                or self.appearance is not None
                or self.feature_suppressed
                or self.position != (0, 0, 0)
            )
        ):
            raise _scale_result_reference()
        object.__setattr__(self, "name", body_label(self.name))
        if self.material is not None and not isinstance(self.material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected typed material.", "model_definition"
            )
        if self.appearance is not None:
            object.__setattr__(self, "appearance", rgb_color(self.appearance))
        if self.feature_name is not None:
            if not can_name(self):
                raise ForgeError(
                    "INVALID_FEATURE",
                    "Expected one Box, cut or native revolve join.",
                    "model_definition",
                )
            body_label(self.feature_name)
        if type(self.feature_suppressed) is not bool or (
            self.feature_suppressed
            and (self.feature_name is None or not can_suppress(self))
        ):
            raise ForgeError(
                "INVALID_FEATURE",
                "Initial suppression requires a named cut.",
                "model_definition",
            )
        if self.operation_name is not None:
            if (
                not isinstance(self.geometry, EdgeModifierIR)
                or not isinstance(self.operation_name, str)
                or not 1 <= len(self.operation_name) <= 128
                or self.operation_name != self.operation_name.strip()
            ):
                raise ForgeError(
                    "INVALID_OPERATION_NAME",
                    "Expected an exact nonempty modifier operation name.",
                    "model_definition",
                )
            if self.operation_name in self.geometry.source.operation_names():
                raise ForgeError(
                    "INVALID_OPERATION_NAME",
                    "Duplicate operation name in receiver history.",
                    "model_definition",
                )
        anchor = _anchor(self.anchor)
        if (
            isinstance(
                self.geometry,
                (
                    BooleanIR,
                    JointCutIR,
                    SplitIR,
                    SplitSideIR,
                    ScaleIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    FeatureMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    ShellIR,
                    DraftIR,
                    HoleIR,
                    PlasticIR,
                    BodyRotateIR,
                    AttachmentIR,
                    AlignmentIR,
                    ExtrudeIR,
                    RevolveIR,
                    LoftIR,
                    SheetBaseIR,
                    SheetContourFlangeIR,
                    SheetFoldIR,
                    SheetEdgeFlangeIR,
                    SheetHemIR,
                    SheetPathFlangeIR,
                    SheetPerforateIR,
                ),
            )
            and anchor is not Anchor.CENTER
        ):
            raise ForgeError(
                "INVALID_ANCHOR", "Composite anchors are deferred.", "model_definition"
            )
        object.__setattr__(self, "anchor", anchor)
        if not isinstance(self.position, tuple) or len(self.position) != 3:
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected XYZ position.", "model_definition"
            )
        x, y, z = self.position
        object.__setattr__(
            self,
            "position",
            (coordinate(x, "x"), coordinate(y, "y"), coordinate(z, "z")),
        )

    def operation_names(self) -> tuple[str, ...]:
        """Return names on the supported ordered material history."""
        return tuple(name for name, _ in self.named_operations())

    def named_operations(self) -> tuple[tuple[str, ShapeIR], ...]:
        """Retain each named operation's exact authored result, newest first."""
        names: list[tuple[str, ShapeIR]] = []
        for current in self.operations.snapshots():
            lineage = lineage_of(current)
            if current.operation_name is not None:
                names.append((current.operation_name, current))
            elif (
                lineage is not None
                and lineage.relation is Relation.CUT
                and (
                    isinstance(current.geometry, HoleIR)
                    or (
                        isinstance(current.geometry, BooleanIR)
                        and isinstance(current.geometry.right.geometry, ExtrudeIR)
                        and isinstance(current.geometry.right.geometry.source, SketchIR)
                        and isinstance(
                            current.geometry.right.geometry.source.plane, Face
                        )
                    )
                )
                and current.feature_name is not None
                and not current.feature_suppressed
            ):
                names.append((current.feature_name, current))
            if lineage is None or lineage.continuity is Continuity.BOUNDARY:
                return tuple(names)
            # A feature pattern retains the receiver, unlike a body pattern.
            # The backend must still observe surviving exact generated faces.
            if (
                lineage.relation
                in (
                    Relation.CUT,
                    Relation.MODIFIER,
                    Relation.TRANSFORM,
                    Relation.MIRROR,
                )
                or (lineage.relation is Relation.JOIN and not lineage.tools)
                or lineage.relation is Relation.PATTERN
            ):
                continue
            return tuple(names)
        return tuple(names)

    def join_operands(self) -> tuple[ShapeIR, ...]:
        """Return the original receiver and the tools of a pure join spine."""
        tools: list[ShapeIR] = []
        current = self
        while True:
            lineage = lineage_of(current)
            if (
                lineage is None
                or lineage.relation is not Relation.JOIN
                or len(lineage.tools) != 1
            ):
                break
            tools.append(lineage.tools[0])
            current = lineage.receiver
        operands = (current, *reversed(tools))
        for operand in operands:
            current = operand
            while True:
                lineage = lineage_of(current)
                if lineage is None or lineage.relation not in (
                    Relation.COPY,
                    Relation.MIRROR,
                    Relation.TRANSFORM,
                ):
                    break
                current = lineage.receiver
            if not isinstance(
                current.geometry,
                (
                    BoxIR,
                    ConeIR,
                    CylinderIR,
                    SphereIR,
                    TorusIR,
                    ExtrudeIR,
                    RevolveIR,
                    LoftIR,
                ),
            ):
                raise ForgeError(
                    "INVALID_EDGE_SELECTION",
                    "Expected independent operands in an uninterrupted join history.",
                    "model_definition",
                )
        if not tools:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected an ordered join history.",
                "model_definition",
            )
        return operands

    def join_edge_index(self, selection: Edges) -> int:
        """Bind named source roles to one authored join, ignoring inherited names."""
        operands = self.join_operands()
        names = tuple(operand.name for operand in operands)
        first, second = selection.names
        if (
            not isinstance(first, str)
            or not isinstance(second, str)
            or None in names
            or len(set(names)) != len(names)
            or names[0] != first
            or second not in names[1:]
        ):
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected unique named receiver and tool in the join history.",
                "model_definition",
            )
        return names.index(second) - 1

    def cut_history(self) -> tuple[ShapeIR, ...]:
        """Return exact legacy applied cuts, newest first, on the receiver."""
        cuts, _ = legacy_pattern_history(self)
        return cuts

    def pattern_history(self) -> tuple[ShapeIR, ...]:
        """Retain existing cut indices; append direct native revolve joins."""
        cuts, joins = legacy_pattern_history(self)
        return (*cuts, *joins)

    def translated(self, x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ShapeIR:
        """Return the same geometry at a relative displacement."""
        partition = _move_partition(self)
        offset = scalar_coordinates(x, y, z)
        if partition is not None:
            if offset == (0, 0, 0):
                return self
            return ShapeIR(BodyMoveIR(self, offset))
        if any(isinstance(value, ScalarIR) for value in offset) or (
            _requires_ordered_literal_move(self)
        ):
            if offset == (0, 0, 0):
                return self
            return ShapeIR(BodyMoveIR(self, offset), name=self.name)
        px, py, pz = self.position
        return replace(
            self,
            position=(
                px + literal_dimension(offset[0]),
                py + literal_dimension(offset[1]),
                pz + literal_dimension(offset[2]),
            ),
        )

    def rotated(self, x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ShapeIR:
        """Rotate about the authored origin, preserving an ordered native feature."""
        if split_history(self) is not None:
            raise _split_result_reference()
        angles = scalar_rotation_angles(x, y, z)
        if angles == (0, 0, 0):
            return self
        return ShapeIR(BodyRotateIR(self, angles), name=self.name)

    def positioned(
        self,
        x: ScalarValue,
        y: ScalarValue,
        z: ScalarValue,
        anchor: Anchor | str | None = None,
    ) -> ShapeIR:
        """Place the selected datum absolutely, retaining the constructor datum."""
        if has_scale_history(self):
            raise _scale_result_reference()
        if split_history(self) is not None:
            raise _split_result_reference()
        authored = scalar_coordinates(x, y, z)
        primitive = self
        while isinstance(primitive.geometry, BodyMoveIR):
            primitive = primitive.geometry.source
        if isinstance(primitive.geometry, PrimitiveIR):
            selected = primitive.anchor if anchor is None else _anchor(anchor)
            wanted = authored
            if selected is not primitive.anchor:
                own = primitive.geometry.anchor_offset(_anchor(primitive.anchor))
                chosen = primitive.geometry.anchor_offset(_anchor(selected))
                wanted = add_xyz(add_xyz(authored, own), negate_xyz(chosen))
            if primitive is self and not any(
                isinstance(value, ScalarIR) for value in wanted
            ):
                return replace(
                    self,
                    position=(
                        literal_dimension(wanted[0]),
                        literal_dimension(wanted[1]),
                        literal_dimension(wanted[2]),
                    ),
                )
            return self.translated(
                *add_xyz(wanted, negate_xyz(self.origin_coordinates()))
            )
        if anchor is not None:
            if not isinstance(self.geometry, (AttachmentIR, AlignmentIR)):
                raise ForgeError(
                    "UNSUPPORTED_PLACEMENT",
                    "Explicit composite anchors are deferred.",
                    "model_definition",
                )
            datum: ScalarXYZ = add(
                self.center_position(),
                _anchor_offset(self.primitive_geometry(), _anchor(anchor)),
            )
        else:
            datum = self.origin_coordinates()
        return self.translated(*add_xyz(authored, negate_xyz(datum)))

    def origin_position(self) -> XYZ:
        """Resolve a numeric authored origin for operations requiring a rigid frame."""
        x, y, z = self.origin_coordinates()
        return (literal_dimension(x), literal_dimension(y), literal_dimension(z))

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the authored origin through ordered symbolic body moves."""
        geometry = self.geometry
        if split_history(self) is not None:
            raise _split_result_reference()
        if isinstance(geometry, JointCutIR):
            raise _joint_result_reference()
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return add(geometry.origin_position(), self.position)
        if isinstance(geometry, AuthoredOriginIR):
            return add_xyz(geometry.origin_coordinates(), self.position)
        return self.position

    def center_position(self) -> tuple[float, float, float]:
        """Resolve the centered geometry position without backend knowledge."""
        if isinstance(self.geometry, ScaleIR):
            raise _scale_result_reference()
        if (
            isinstance(self.geometry, (SplitIR, SplitSideIR))
            or split_history(self) is not None
        ):
            raise _split_result_reference()
        if isinstance(self.geometry, JointCutIR):
            raise _joint_result_reference()
        if isinstance(self.geometry, (AttachmentIR, AlignmentIR)):
            return self.local_frame().point
        if (
            isinstance(
                self.geometry,
                (
                    BooleanIR,
                    JointCutIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    FeatureMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    ShellIR,
                    DraftIR,
                    HoleIR,
                    PlasticIR,
                    BodyRotateIR,
                    ExtrudeIR,
                    RevolveIR,
                    LoftIR,
                    SheetBaseIR,
                    SheetContourFlangeIR,
                    SheetFoldIR,
                    SheetEdgeFlangeIR,
                    SheetHemIR,
                    SheetPathFlangeIR,
                    SheetPerforateIR,
                ),
            )
            or self.anchor is Anchor.CENTER
        ):
            return self.position
        x, y, z = self.position
        dx, dy, dz = _anchor_offset(self.geometry, _anchor(self.anchor))
        return (x - dx, y - dy, z - dz)

    def primitive_center_coordinates(self) -> ScalarXYZ:
        """Resolve primitive center coordinates while retaining symbolic dimensions."""
        geometry = self.geometry
        if not isinstance(geometry, PrimitiveIR):
            return self.center_position()
        dx, dy, dz = geometry.anchor_offset(_anchor(self.anchor))
        x, y, z = self.position
        return (
            add_scalar(x, scale_scalar(dx, -1)),
            add_scalar(y, scale_scalar(dy, -1)),
            add_scalar(z, scale_scalar(dz, -1)),
        )

    def local_frame(self) -> Frame:
        """Return the primitive's numeric canonical center frame."""
        geometry = self.geometry
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return geometry.center_frame().translated(self.position)
        return self.orientation_frame().translated(self.center_position())

    def orientation_frame(self) -> Frame:
        """Resolve orientation without evaluating symbolic lengths or position."""
        geometry = self.geometry
        if isinstance(geometry, ScaleIR):
            raise _scale_result_reference()
        if (
            isinstance(geometry, (SplitIR, SplitSideIR))
            or split_history(self) is not None
        ):
            raise _split_result_reference()
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return geometry.orientation_frame()
        if isinstance(
            geometry,
            (
                BooleanIR,
                JointCutIR,
                BodyMoveIR,
                BodyMirrorIR,
                FeatureMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                ShellIR,
                DraftIR,
                HoleIR,
                PlasticIR,
                BodyRotateIR,
                ExtrudeIR,
                RevolveIR,
                LoftIR,
                SheetBaseIR,
                SheetContourFlangeIR,
                SheetFoldIR,
                SheetEdgeFlangeIR,
                SheetHemIR,
                SheetPathFlangeIR,
                SheetPerforateIR,
            ),
        ):
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Composite references are deferred.",
                "model_definition",
            )
        return geometry.orientation_frame()

    def primitive_geometry(self) -> PrimitiveIR:
        """Resolve the primitive dimensions and orientation for lowering."""
        geometry = self.geometry
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return geometry.effective_geometry()
        if isinstance(geometry, PrimitiveIR):
            return geometry
        raise ForgeError(
            "INVALID_GEOMETRY", "Expected a primitive.", "model_definition"
        )

    def to_dict(self) -> dict[str, object]:
        """Return inspectable geometry, datum and local placement."""
        result: dict[str, object] = {
            "geometry": self.geometry.to_dict(),
            "position": list(self.position),
        }
        if self.anchor is not Anchor.CENTER:
            result["anchor"] = _anchor(self.anchor).value
        if self.name is not None:
            result["name"] = self.name
        if self.feature_name is not None:
            result["feature"] = self.feature_name
        if self.feature_suppressed:
            result["feature_suppressed"] = True
        if self.operation_name is not None:
            result["operation_name"] = self.operation_name
        if self.material is not None:
            result["material"] = self.material.to_dict()
        if self.appearance is not None:
            result["appearance"] = self.appearance
        return result


@dataclass(frozen=True)
class BooleanIR(AuthoredOriginIR):
    """Composite geometry with an ordered target and tool Shape."""

    left: ShapeIR
    right: ShapeIR
    operation: Literal["join", "cut", "intersect"] = "join"

    def lineage(self) -> Lineage:
        """Keep material receiver and tool branches separate by identity."""
        return Lineage(
            self.left,
            tools=(self.right,),
            source_keys=(self.right,),
            relation=Relation(self.operation),
            source_continuity=(
                SourceContinuity.RETAIN
                if self.operation == "cut"
                else SourceContinuity.STOP
            ),
        )

    def __post_init__(self) -> None:
        """Reject invalid direct IR input."""
        if (
            not isinstance(self.left, ShapeIR)
            or not isinstance(self.right, ShapeIR)
            or self.operation not in {"join", "cut", "intersect"}
        ):
            raise ForgeError(
                "INVALID_BOOLEAN",
                "Expected two ShapeIR operands and join, cut or intersect.",
                "model_definition",
            )

        right = self.right.geometry
        if (
            isinstance(right, ExtrudeIR)
            and right.is_unbounded
            and (
                self.operation != "cut"
                or not isinstance(right.source, SketchIR)
                or not isinstance(right.source.plane, (Face, Reference))
                or right.source.plane.owner is not self.left
                or self.right.position != (0, 0, 0)
            )
        ):
            raise ForgeError(
                "INVALID_EXTRUDE",
                "Through-all requires subtraction from its exact support body.",
                "model_definition",
            )
        if isinstance(right, ExtrudeIR) and right.to_next and self.operation != "cut":
            raise ForgeError(
                "INVALID_EXTRUDE",
                "To Next material operations require an exact cut receiver.",
                "model_definition",
            )

    def is_direct_revolve_join(self) -> bool:
        """Identify an authored join with an unshifted, unnamed revolve operand."""
        return (
            self.operation == "join"
            and isinstance(self.right.geometry, RevolveIR)
            and self.right.position == (0, 0, 0)
            and self.right.name is None
        )

    def origin_coordinates(self) -> ScalarXYZ:
        """Keep the authored origin of the Boolean's left operand."""
        return self.left.origin_coordinates()

    def to_dict(self) -> dict[str, object]:
        """Preserve the authored dependency tree."""
        return {
            "type": "boolean",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


@dataclass(frozen=True)
class JointCutIR(OperationIR):
    """One material cut over ordered equal-status authored target results."""

    def operands(self) -> OperandCollection:
        """Expose equal-status target roles and the separate cutting tool."""
        return OperandCollection(
            (
                *(OperandReference("target", target) for target in self.targets),
                OperandReference("tool", self.tool),
            )
        )

    def material_dependencies(self) -> tuple[ShapeIR, ...]:
        """All targets are dependencies; no arbitrary primary receiver."""
        return (*self.targets, self.tool)

    targets: tuple[ShapeIR, ...]
    tool: ShapeIR

    def __post_init__(self) -> None:
        """Validate identity without imposing an engine's supported scope."""
        if (
            not isinstance(self.targets, tuple)
            or len(self.targets) < 2
            or not all(isinstance(target, ShapeIR) for target in self.targets)
            or len({id(target) for target in self.targets}) != len(self.targets)
            or not isinstance(self.tool, ShapeIR)
            or any(target is self.tool for target in self.targets)
        ):
            raise ForgeError(
                "INVALID_BOOLEAN",
                "Joint cut requires distinct authored targets and a separate tool.",
                "model_definition",
            )

    def to_dict(self) -> dict[str, object]:
        """Preserve ordered material dependencies without a privileged receiver."""
        return {
            "type": "joint_cut",
            "targets": [target.to_dict() for target in self.targets],
            "tool": self.tool.to_dict(),
        }


@dataclass(frozen=True)
class SplitIR(OperationIR):
    """Partition one exact authored material source by an oriented owner-local plane."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored plane."""
        return (OperandReference("plane", self.plane),)

    source: ShapeIR
    plane: Plane | ConstructionPlaneIR
    keep: Keep = Keep.BOTH

    def __post_init__(self) -> None:
        """Validate neutral intent without assigning a body count or engine identity."""
        if not isinstance(self.source, ShapeIR) or not isinstance(
            self.plane, (Plane, ConstructionPlaneIR)
        ):
            raise ForgeError(
                "INVALID_SPLIT", "Expected a shape and plane.", "model_definition"
            )
        if not isinstance(self.keep, Keep):
            raise ForgeError(
                "INVALID_SPLIT", "Expected a Keep value.", "model_definition"
            )
        if (
            isinstance(self.source.geometry, JointCutIR)
            or split_history(self.source) is not None
        ):
            raise _split_result_reference()

    def lineage(self) -> Lineage:
        """Expose a material dependency, not a continuing scalar receiver."""
        return Lineage(
            self.source, relation=Relation.PARTITION, continuity=Continuity.BOUNDARY
        )

    def to_dict(self) -> dict[str, object]:
        """Retain the complete partition intent and editable plane."""
        return {
            "type": "split",
            **({"keep": self.keep.value} if self.keep is not Keep.BOTH else {}),
            "source": self.source.to_dict(),
            "plane": (
                self.plane.value
                if isinstance(self.plane, Plane)
                else self.plane.to_dict()
            ),
        }


@dataclass(frozen=True)
class SplitSideIR:
    """One oriented material role of an exact complete partition."""

    producer: ShapeIR
    keep: Keep

    def __post_init__(self) -> None:
        """Require one complete producer and an explicit oriented role."""
        if (
            not isinstance(self.producer, ShapeIR)
            or not isinstance(self.producer.geometry, SplitIR)
            or self.producer.geometry.keep is not Keep.BOTH
            or self.keep not in (Keep.POSITIVE, Keep.NEGATIVE)
            or not isinstance(self.keep, Keep)
        ):
            raise _split_result_reference()

    def lineage(self) -> Lineage:
        """Keep the original producer dependency without copying its stock."""
        return Lineage(
            self.producer, relation=Relation.PARTITION, continuity=Continuity.BOUNDARY
        )

    def to_dict(self) -> dict[str, object]:
        """Inspect the role and producer; owner serialization binds shared identity."""
        return {
            "type": "split_side",
            "role": self.keep.value,
            "producer": self.producer.to_dict(),
        }


@dataclass(frozen=True)
class ScaleIR(AuthoredOriginIR):
    """Scale one material receiver about a fixed or associated point."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored pivot."""
        return (OperandReference("pivot", self.origin),)

    source: ShapeIR
    factor: ScalarValue | ScalarXYZ = field(metadata={"unit_role": ""})
    origin: XYZ | ScalePivot = (0, 0, 0)

    def __post_init__(self) -> None:
        """Validate positive factors and the selected pivot."""
        if not isinstance(self.source, ShapeIR):
            raise _invalid_scale("Expected one material source.")
        if (
            isinstance(self.source.geometry, JointCutIR)
            or split_history(self.source) is not None
        ):
            raise _invalid_scale("Expected a continuable material source.")
        try:
            if isinstance(self.factor, tuple):
                if len(self.factor) != 3:
                    raise _invalid_scale("Expected three XYZ factors.")
                x, y, z = self.factor
                factor: ScalarValue | ScalarXYZ = (
                    positive_scalar_dimension(x, "scale x"),
                    positive_scalar_dimension(y, "scale y"),
                    positive_scalar_dimension(z, "scale z"),
                )
            else:
                factor = positive_scalar_dimension(self.factor, "scale factor")
            if isinstance(self.origin, ScalePivot):
                origin: XYZ | ScalePivot = self.origin
                _scale_pivot_relative(self.source, self.origin)
            else:
                if not isinstance(self.origin, tuple) or len(self.origin) != 3:
                    raise _invalid_scale("Expected a literal XYZ or ScalePivot.")
                ox, oy, oz = self.origin
                origin = (coordinate(ox, "x"), coordinate(oy, "y"), coordinate(oz, "z"))
        except ForgeError as error:
            if error.code == "INVALID_SCALE":
                raise
            raise _invalid_scale(
                "Factors must be finite and positive; pivot must be valid."
            ) from error
        object.__setattr__(self, "factor", factor)
        object.__setattr__(self, "origin", origin)

    def lineage(self) -> Lineage:
        """Retain the same material receiver, not a new partition."""
        return Lineage(
            self.source,
            relation=Relation.TRANSFORM,
            use=MaterialUse.SCALE,
            source_continuity=SourceContinuity.RETAIN,
        )

    def origin_coordinates(self) -> ScalarXYZ:
        """Transform the authored origin while retaining its dependencies."""
        x, y, z = self.source.origin_coordinates()
        fx, fy, fz = self.factors()
        if isinstance(self.origin, ScalePivot):
            dx, dy, dz = _scale_pivot_relative(self.source, self.origin)
            return (
                add_scalar(x, scale_length_by(dx, add_scalar(1, scale_scalar(fx, -1)))),
                add_scalar(y, scale_length_by(dy, add_scalar(1, scale_scalar(fy, -1)))),
                add_scalar(z, scale_length_by(dz, add_scalar(1, scale_scalar(fz, -1)))),
            )
        ox, oy, oz = self.origin

        def transform(
            point: ScalarValue, pivot: float, factor: ScalarValue
        ) -> ScalarValue:
            return add_scalar(pivot, scale_length_by(add_scalar(point, -pivot), factor))

        return transform(x, ox, fx), transform(y, oy, fy), transform(z, oz, fz)

    def factors(self) -> ScalarXYZ:
        """Return the three factors without changing the authored form."""
        if isinstance(self.factor, tuple):
            return self.factor
        return (self.factor, self.factor, self.factor)

    def pivot_coordinates(self) -> ScalarXYZ:
        """Resolve the selected point before this scale, retaining expressions."""
        if isinstance(self.origin, ScalePivot):
            return add_xyz(
                self.source.origin_coordinates(),
                _scale_pivot_relative(self.source, self.origin),
            )
        return self.origin

    def to_dict(self) -> dict[str, object]:
        """Retain the authored factor form, expressions and point selector."""
        return {
            "type": "scale",
            "source": self.source.to_dict(),
            "factor": (
                [dimension_dict(value) for value in self.factor]
                if isinstance(self.factor, tuple)
                else dimension_dict(self.factor)
            ),
            "origin": (
                self.origin.to_dict()
                if isinstance(self.origin, ScalePivot)
                else list(self.origin)
            ),
        }


@dataclass(frozen=True)
class BodyMoveIR(SourceOperationIR):
    """An ordered relative translation of a previously constructed body."""

    source: ShapeIR
    offset: ScalarXYZ

    def lineage(self) -> Lineage:
        """Preserve the authored receiver through a transformation."""
        return Lineage(
            self.source,
            relation=Relation.TRANSFORM,
            use=MaterialUse.MOVE,
            source_continuity=SourceContinuity.RETAIN,
        )

    def __post_init__(self) -> None:
        """Validate source and preserve an ordered symbolic or literal displacement."""
        if not isinstance(self.offset, tuple) or len(self.offset) != 3:
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected XYZ offset.", "model_definition"
            )
        if not isinstance(self.source, ShapeIR):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected a composite body.", "model_definition"
            )
        partition = _move_partition(self.source)
        if (
            partition is None
            and not any(isinstance(value, ScalarIR) for value in self.offset)
            and not _requires_ordered_literal_move(self.source)
        ):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected a composite body.", "model_definition"
            )
        x, y, z = self.offset
        offset = scalar_coordinates(x, y, z)
        if offset == (0, 0, 0):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected nonzero offset.", "model_definition"
            )
        object.__setattr__(self, "offset", offset)

    def origin_coordinates(self) -> ScalarXYZ:
        """Translate the authored source datum without evaluating expressions."""
        return add_xyz(self.source.origin_coordinates(), self.offset)

    def to_dict(self) -> dict[str, object]:
        """Retain the source history and relative displacement."""
        return {
            "type": "body_move",
            "source": self.source.to_dict(),
            "offset": [dimension_dict(value) for value in self.offset],
        }


@dataclass(frozen=True)
class FeatureMirrorIR(SourceOperationIR):
    """Reflect exact applied operations while preserving their receiver."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the mirror plane and exact earlier operation snapshots."""
        return (
            OperandReference("plane", self.plane),
            *(OperandReference("operation", node) for node in self.feature_sources()),
        )

    source: ShapeIR
    plane: Plane | ConstructionPlaneIR
    operation_refs: tuple[int, ...]

    def lineage(self) -> Lineage:
        """Keep the original receiver and its operation history."""
        return Lineage(
            self.source,
            relation=Relation.MIRROR,
            source_continuity=SourceContinuity.RETAIN,
        )

    def __post_init__(self) -> None:
        """Validate exact authored references and the owner-local plane."""
        if not isinstance(self.source, ShapeIR) or not isinstance(
            self.plane, (Plane, ConstructionPlaneIR)
        ):
            raise ForgeError(
                "INVALID_MIRROR",
                "Expected a shape and named Plane.",
                "model_definition",
            )
        self.feature_sources()
        object.__setattr__(
            self, "operation_refs", tuple(sorted(self.operation_refs, reverse=True))
        )

    def feature_sources(self) -> tuple[ShapeIR, ...]:
        """Resolve the selected operations in their original timeline order."""
        return resolve_operation_refs(
            self.source, self.operation_refs, eligible=is_pattern_source
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize authored selection without backend feature names."""
        return {
            "type": "feature_mirror",
            "source": self.source.to_dict(),
            "plane": (
                self.plane.value
                if isinstance(self.plane, Plane)
                else self.plane.to_dict()
            ),
            "operation_refs": list(self.operation_refs),
        }


@dataclass(frozen=True)
class BodyMirrorIR(SourceOperationIR):
    """An ordered reflection of one previously constructed body."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored plane."""
        return (OperandReference("plane", self.plane),)

    source: ShapeIR
    plane: Plane | ConstructionPlaneIR

    def lineage(self) -> Lineage:
        """Expose the dependency without sharing its private receiver history."""
        return Lineage(
            self.source,
            relation=Relation.MIRROR,
            continuity=Continuity.BOUNDARY,
            source_continuity=SourceContinuity.DEFINITION,
        )

    def __post_init__(self) -> None:
        """Validate one shape and an explicit named plane."""
        if not isinstance(self.source, ShapeIR) or not isinstance(
            self.plane, (Plane, ConstructionPlaneIR)
        ):
            raise ForgeError(
                "INVALID_MIRROR",
                "Expected a shape and named Plane.",
                "model_definition",
            )

    def origin_position(self) -> XYZ:
        """Read a numeric reflected datum for numeric inspection."""
        x, y, z = self.origin_coordinates()
        return (literal_dimension(x), literal_dimension(y), literal_dimension(z))

    def origin_coordinates(self) -> ScalarXYZ:
        """Reflect the authored datum without evaluating symbolic coordinates."""
        if isinstance(self.plane, ConstructionPlaneIR):
            return self.plane.reflect(self.source.origin_coordinates())
        x, y, z = self.source.origin_coordinates()
        if self.plane is Plane.XY:
            return (x, y, scale_scalar(z, -1))
        if self.plane is Plane.XZ:
            return (x, scale_scalar(y, -1), z)
        return (scale_scalar(x, -1), y, z)

    def to_dict(self) -> dict[str, object]:
        """Retain the native reflection dependency."""
        return {
            "type": "body_mirror",
            "source": self.source.to_dict(),
            "plane": (
                self.plane.value
                if isinstance(self.plane, Plane)
                else self.plane.to_dict()
            ),
        }


@dataclass(frozen=True)
class BodyCopyIR(SourceOperationIR):
    """An independent native copy of an authored source body."""

    source: ShapeIR

    def lineage(self) -> Lineage:
        """Expose the dependency without sharing its private receiver history."""
        return Lineage(
            self.source,
            relation=Relation.COPY,
            continuity=Continuity.BOUNDARY,
            source_continuity=SourceContinuity.DEFINITION,
        )

    def __post_init__(self) -> None:
        """Validate the source reference."""
        if not isinstance(self.source, ShapeIR):
            raise ForgeError(
                "INVALID_BODY_COPY", "Expected a source shape.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Retain the source dependency for inspection."""
        return {"type": "body_copy", "source": self.source.to_dict()}


@dataclass(frozen=True)
class BodyRenameIR(SourceOperationIR):
    """A native body rename retaining its source geometry."""

    source: ShapeIR
    name: str

    def lineage(self) -> Lineage:
        """Preserve the authored receiver through a transformation."""
        return Lineage(
            self.source,
            relation=Relation.TRANSFORM,
            source_continuity=SourceContinuity.RETAIN,
        )

    def __post_init__(self) -> None:
        """Require one source and an explicit nonempty label."""
        if not isinstance(self.source, ShapeIR) or body_label(self.name) is None:
            raise ForgeError(
                "INVALID_BODY_NAME", "Expected a source and name.", "model_definition"
            )
        object.__setattr__(self, "name", body_label(self.name))

    def to_dict(self) -> dict[str, object]:
        """Retain the source dependency and requested label."""
        return {
            "type": "body_rename",
            "source": self.source.to_dict(),
            "name": self.name,
        }


@dataclass(frozen=True)
class BodyRotateIR(SourceOperationIR):
    """Ordered rigid body rotation about the source's authored origin."""

    source: ShapeIR
    angles: ScalarXYZ = field(metadata={"unit_role": "deg"})

    def lineage(self) -> Lineage:
        """Preserve the authored receiver through a transformation."""
        return Lineage(
            self.source,
            relation=Relation.TRANSFORM,
            use=MaterialUse.ROTATE,
            source_continuity=SourceContinuity.RETAIN,
        )

    def __post_init__(self) -> None:
        """Validate a typed source and finite nonzero XYZ degrees."""
        if not isinstance(self.source, ShapeIR) or (
            not isinstance(self.angles, tuple) or len(self.angles) != 3
        ):
            raise ForgeError(
                "INVALID_ROTATION",
                "Expected a shape and XYZ degrees.",
                "model_definition",
            )
        x, y, z = self.angles
        angles = scalar_rotation_angles(x, y, z)
        if angles == (0, 0, 0):
            raise ForgeError(
                "INVALID_ROTATION", "Expected nonzero rotation.", "model_definition"
            )
        object.__setattr__(self, "angles", angles)

    def to_dict(self) -> dict[str, object]:
        """Retain the source and degrees, not native identities."""
        return {
            "type": "body_rotate",
            "source": self.source.to_dict(),
            "angles": [dimension_dict(value) for value in self.angles],
        }


@dataclass(frozen=True)
class BodyPatternIR(SourceOperationIR):
    """Repeat one body or exact applied operations in its history."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the optional guide and exact earlier operation snapshots."""
        result = tuple(
            OperandReference("operation", node) for node in self.feature_sources()
        )
        if self.path is not None:
            result += (OperandReference("guide", self.path),)
        return result

    source: ShapeIR
    kind: Literal["linear", "rectangular", "circular", "path"]
    counts: tuple[ScalarValue | None, ...] = field(metadata={"unit_role": ""})
    spacing: tuple[ScalarValue | None, ...]
    direction: XYZ
    direction2: XYZ | None = None
    angle: ScalarValue = field(default=360, metadata={"unit_role": "deg"})
    alignment: tuple[str, ...] = ("start",)
    reversed: tuple[bool, ...] = (False,)
    feature: str | None = None
    path: SketchIR | None = None
    source_step: int | None = None
    operation_ref: int | None = None
    operation_refs: tuple[int, ...] | None = None
    suppress: tuple[int | tuple[int, int], ...] = ()
    extent: ScalarValue | None = None
    spacing_list: tuple[ScalarValue, ...] | None = None
    copy_at_end: bool = False

    extent2: ScalarValue | None = None
    spacing_list2: tuple[ScalarValue, ...] | None = None
    copy_at_end2: bool = False

    def initial_row(self, axis: int) -> tuple[tuple[float, ...], float | None]:
        """Evaluate one authored linear direction without freezing expressions."""
        return linear_row(
            self.counts[axis] if len(self.counts) > axis else None,
            self.spacing[axis] if len(self.spacing) > axis else None,
            self.extent if axis == 0 else self.extent2,
            self.spacing_list if axis == 0 else self.spacing_list2,
            self.copy_at_end if axis == 0 else self.copy_at_end2,
            self.alignment[axis],
            self.reversed[axis],
            code="INVALID_SHAPE_PATTERN",
        )

    @property
    def initial_counts(self) -> tuple[int, ...]:
        """Evaluate initial quantity without changing authored expressions."""
        if self.kind in ("linear", "rectangular"):
            counts = tuple(
                len(self.initial_row(axis)[0]) for axis in range(len(self.alignment))
            )
            return tuple(pattern_counts(counts, code="INVALID_SHAPE_PATTERN"))
        return tuple(
            int(scalar_value(value)) for value in self.counts if value is not None
        )

    @property
    def has_feature_source(self) -> bool:
        """Distinguish a feature selector from a whole-body pattern."""
        return any(
            value is not None
            for value in (
                self.feature,
                self.source_step,
                self.operation_ref,
                self.operation_refs,
            )
        )

    def lineage(self) -> Lineage:
        """Distinguish a feature repetition from a whole-body repetition."""
        continuity = Continuity.SAME if self.has_feature_source else Continuity.BOUNDARY
        return Lineage(
            self.source,
            relation=Relation.PATTERN,
            continuity=continuity,
            source_continuity=(
                SourceContinuity.RETAIN
                if self.has_feature_source
                else SourceContinuity.STOP
            ),
        )

    def __post_init__(self) -> None:
        """Validate original-inclusive quantities and one source history."""
        axes = 2 if self.kind == "rectangular" else 1
        if (
            self.kind not in ("linear", "rectangular", "circular", "path")
            or (
                self.kind == "linear"
                and (len(self.counts) > 1 or len(self.spacing) > 1)
            )
            or (
                self.kind == "rectangular"
                and (len(self.counts) != 2 or len(self.spacing) != 2)
            )
            or (
                self.kind in ("circular", "path")
                and (
                    len(self.counts) != axes
                    or len(self.spacing) != (0 if self.kind == "circular" else axes)
                    or any(v is None for v in (*self.counts, *self.spacing))
                    or self.extent is not None
                    or self.spacing_list is not None
                    or self.copy_at_end
                )
            )
            or (
                self.kind != "rectangular"
                and (
                    self.extent2 is not None
                    or self.spacing_list2 is not None
                    or self.copy_at_end2
                )
            )
            or type(self.copy_at_end) is not bool
            or type(self.copy_at_end2) is not bool
            or len(self.alignment) != axes
            or len(self.reversed) != axes
            or any(a not in ("start", "center", "end") for a in self.alignment)
            or any(type(v) is not bool for v in self.reversed)
        ):
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Invalid pattern arguments.",
                "model_definition",
            )
        if any(isinstance(v, bool) for v in (*self.counts, *self.spacing, self.angle)):
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Expected numeric quantities.",
                "model_definition",
            )
        try:
            if self.kind in ("linear", "rectangular"):
                counts = list(self.initial_counts)
            else:
                counts = pattern_counts(
                    tuple(v for v in self.counts if v is not None),
                    code="INVALID_SHAPE_PATTERN",
                )
                for pitch in self.spacing:
                    assert pitch is not None
                    pattern_scalar(pitch, code="INVALID_SHAPE_PATTERN")
        except ForgeError as error:
            if error.code != "INVALID_SHAPE_PATTERN":
                raise
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Invalid count, pitch or angle.",
                "model_definition",
            ) from error
        minimum = 1 if self.kind in ("linear", "rectangular") else 2
        if counts[0] < minimum or not 0 < abs(scalar_value(self.angle)) <= 360:
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Invalid count, pitch or angle.",
                "model_definition",
            )
        if self.kind == "path":
            path = self.path
            if (
                not isinstance(path, SketchIR)
                or not isinstance(path.plane, Plane)
                or path.origin is not None
                or path.rotation is not None
                or len(path.entities) != 1
                or not isinstance(path.entities[0], ContourIR)
                or path.patterns
                or any(
                    vertex.radius is not None for vertex in path.entities[0].vertices
                )
            ):
                raise ForgeError(
                    "INVALID_SHAPE_PATTERN",
                    "Path requires one unrounded closed contour on a principal sketch plane.",
                    "model_definition",
                )
        elif self.path is not None:
            raise ForgeError(
                "INVALID_SHAPE_PATTERN", "Unexpected path.", "model_definition"
            )
        if self.has_feature_source:
            self.feature_sources()
        if self.suppress:
            self._validate_suppression(counts)
        if self.operation_refs is not None:
            object.__setattr__(
                self, "operation_refs", tuple(sorted(self.operation_refs, reverse=True))
            )

    def feature_sources(self) -> tuple[ShapeIR, ...]:
        """Resolve exact applied operations in timeline order."""
        refs = self.operation_refs
        if refs is None:
            return (self.feature_source(),) if self.has_feature_source else ()
        if (
            any(
                v is not None
                for v in (self.feature, self.source_step, self.operation_ref)
            )
            or not isinstance(refs, tuple)
            or len(refs) < 2
        ):
            raise ForgeError(
                "INVALID_FEATURE",
                "Expected distinct applied operation selectors.",
                "model_definition",
            )
        return resolve_operation_refs(self.source, refs, eligible=is_pattern_source)

    def feature_source(self) -> ShapeIR:
        """Resolve one exact operation from a legacy selector or spine offset."""
        if self.operation_refs is not None:
            raise ForgeError(
                "INVALID_FEATURE", "Expected one applied source.", "model_definition"
            )
        if self.operation_ref is not None:
            if self.feature is not None or self.source_step is not None:
                raise ForgeError(
                    "INVALID_FEATURE",
                    "Expected one applied operation selector.",
                    "model_definition",
                )
            return at_history_offset(
                self.source, self.operation_ref, eligible=is_pattern_source
            )
        cuts = self.source.pattern_history()
        if self.source_step is not None:
            if (
                self.feature is None
                and type(self.source_step) is int
                and 0 <= self.source_step < len(cuts)
            ):
                return cuts[self.source_step]
        elif self.feature is not None:
            matches = [cut for cut in cuts if cut.feature_name == self.feature]
            if len(matches) == 1:
                return matches[0]
        raise ForgeError(
            "INVALID_FEATURE",
            "Expected one applied cut or native revolve join.",
            "model_definition",
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize authored pattern quantities, never native IDs."""
        result: dict[str, object] = {
            "type": "body_pattern",
            "source": self.source.to_dict(),
            "kind": self.kind,
            "counts": [None if v is None else dimension_dict(v) for v in self.counts],
            "spacing": [None if v is None else dimension_dict(v) for v in self.spacing],
            "direction": list(self.direction),
            "direction2": None if self.direction2 is None else list(self.direction2),
            "angle": dimension_dict(self.angle),
            "alignment": list(self.alignment),
            "reversed": list(self.reversed),
            "feature": self.feature,
        }
        if self.source_step is not None:
            result["source_step"] = self.source_step
        if self.operation_ref is not None:
            result["operation_ref"] = self.operation_ref
        if self.operation_refs is not None:
            result["operation_refs"] = list(self.operation_refs)
        if self.suppress:
            result["suppress"] = [
                list(index) if isinstance(index, tuple) else index
                for index in self.suppress
            ]
        if self.path is not None:
            result["path"] = self.path.to_dict()
        if self.extent is not None:
            result["extent"] = dimension_dict(self.extent)
        if self.spacing_list is not None:
            result["spacing_list"] = [dimension_dict(v) for v in self.spacing_list]
        if self.copy_at_end:
            result["copy_at_end"] = True
        if self.extent2 is not None:
            result["extent2"] = dimension_dict(self.extent2)
        if self.spacing_list2 is not None:
            result["spacing_list2"] = [dimension_dict(v) for v in self.spacing_list2]
        if self.copy_at_end2:
            result["copy_at_end2"] = True
        return result

    def suppression_grid(self) -> tuple[tuple[int, int], ...]:
        """Represent omitted positions on a grid, using one row for other modes."""
        if self.kind == "rectangular":
            if any(not isinstance(index, tuple) for index in self.suppress):
                raise self._invalid_suppression("Expected zero-based grid index pairs.")
            return tuple(index for index in self.suppress if isinstance(index, tuple))
        if any(type(index) is not int for index in self.suppress):
            raise self._invalid_suppression("Expected zero-based integer indices.")
        return tuple((index, 0) for index in self.suppress if isinstance(index, int))

    def suppression_axes(self) -> tuple[tuple[str, str], tuple[bool, bool]]:
        """Order initial positions by authored axis or path travel direction."""
        if self.kind == "rectangular":
            return (
                (self.alignment[0], self.alignment[1]),
                (
                    physical_reversal(self.reversed[0], self.initial_row(0)[1] or 0),
                    physical_reversal(self.reversed[1], self.initial_row(1)[1] or 0),
                ),
            )
        if self.kind == "path":
            return ("start", "start"), (False, False)
        pitch = (
            scalar_value(self.angle)
            if self.kind == "circular"
            else (self.initial_row(0)[1] or 0)
        )
        reverse = physical_reversal(self.reversed[0], pitch)
        return (self.alignment[0], "start"), (reverse, False)

    def _validate_suppression(self, counts: list[int]) -> None:
        """Validate initial positions independently of SolidCraft slot numbers."""
        if not self.has_feature_source:
            raise self._invalid_suppression(
                "Instance suppression requires a feature pattern."
            )
        shape = (int(counts[0]), int(counts[1]) if len(counts) == 2 else 1)
        indices = self.suppression_grid()
        alignment, reversed_axes = self.suppression_axes()
        validate_grid_indices(indices, shape, code="INVALID_SHAPE_PATTERN")
        original = tuple(
            grid_origin_index(n, align, reverse)
            for n, align, reverse in zip(shape, alignment, reversed_axes, strict=True)
        )
        if original in indices:
            raise self._invalid_suppression("The original seed cannot be suppressed.")

    @staticmethod
    def _invalid_suppression(message: str) -> ForgeError:
        return ForgeError("INVALID_SHAPE_PATTERN", message, "model_definition")


@dataclass(frozen=True)
class Face:
    """An unresolved native planar face on an exact authored Shape snapshot."""

    owner: ShapeIR
    selector: Faces
    local: bool = False

    def __post_init__(self) -> None:
        """Reject invalid face intent without consulting a kernel."""
        if (
            not isinstance(self.owner, ShapeIR)
            or not isinstance(self.selector, Faces)
            or type(self.local) is not bool
        ):
            raise ForgeError(
                "INVALID_FACE_REFERENCE",
                "Expected a Shape and a cardinal Faces or shell-relative value.",
                "model_definition",
            )
        if has_scale_history(self.owner):
            raise _scale_result_reference()
        if split_history(self.owner) is not None:
            raise _split_result_reference()
        if isinstance(self.owner.geometry, JointCutIR):
            raise _joint_result_reference()


@dataclass(frozen=True)
class Reference:
    """A named reference point and orientation on a specific body definition."""

    owner: ShapeIR
    name: Literal["origin", "center", "top", "bottom", "left", "right", "front", "back"]

    def __post_init__(self) -> None:
        """Validate owner and authored reference name without resolving geometry."""
        if not isinstance(self.owner, ShapeIR) or self.name not in {
            "origin",
            "center",
            "top",
            "bottom",
            "left",
            "right",
            "front",
            "back",
        }:
            raise ForgeError(
                "INVALID_REFERENCE",
                "Expected a named object datum.",
                "model_definition",
            )
        if has_scale_history(self.owner):
            raise _scale_result_reference()
        if split_history(self.owner) is not None:
            raise _split_result_reference()
        if isinstance(self.owner.geometry, JointCutIR):
            raise _joint_result_reference()

    @property
    def is_extrusion_datum(self) -> bool:
        """Identify a cardinal datum on the supported extrusion history."""
        return self.name not in {"origin", "center"} and _has_extrusion_datum(
            self.owner
        )

    def extrusion_datum(self) -> tuple[ScalarXYZ, Frame]:
        """Return the extrusion reference, retaining parameter expressions."""
        if self.name in {"origin", "center"}:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Expected a cardinal extrusion datum.",
                "model_definition",
            )
        normal = Anchor(self.name).vector
        return _extrusion_datum(self.owner, normal)

    def orientation_frame(self) -> Frame:
        """Return the orientation of the named reference."""
        if self.is_extrusion_datum:
            return self.extrusion_datum()[1]
        center = self.owner.orientation_frame()
        if self.name in {"origin", "center"}:
            return center
        return center.cardinal(Anchor(self.name).vector)

    def primitive_datum(self) -> tuple[ScalarXYZ, Frame] | None:
        """Return the reference coordinates and orientation of a supported primitive."""
        if self.name in {"origin", "center"}:
            return None
        return _primitive_cardinal_datum(self.owner, Anchor(self.name).vector)

    def frame(self) -> Frame:
        """Return the reference point and its outward-facing coordinate system."""
        if self.is_extrusion_datum:
            origin, basis = self.extrusion_datum()
            px, py, pz = (scalar_value(value) for value in origin)
            return basis.translated((px, py, pz))
        center = self.owner.local_frame()
        if self.name == "origin":
            return Frame(self.owner.origin_position(), center.x, center.y, center.z)
        if self.name == "center":
            return center
        geometry = self.owner.geometry
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            geometry = geometry.child.owner.geometry
        half = (
            geometry.local_cardinal_half_extents()
            if isinstance(geometry, PrimitiveIR)
            else None
        )
        if half is None:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Expected a primitive datum.",
                "model_definition",
            )
        # Direct primitive frames remain literal-only, including dimensions
        # on other axes. Occurrence placement uses primitive_datum instead.
        hx, hy, hz = (literal_dimension(value) for value in half)
        normal = Anchor(self.name).vector
        point = add(
            center.point,
            center.vector((normal[0] * hx, normal[1] * hy, normal[2] * hz)),
        )
        return center.cardinal(normal).translated(point)

    def to_dict(self) -> dict[str, object]:
        """Return the reference name and body definition as a dictionary."""
        return {"owner": self.owner.to_dict(), "name": self.name}


@dataclass(frozen=True)
class AttachmentIR(OperationIR):
    """Position and orient a child primitive using two owned references."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Keep exact reference identities distinct from material participants."""
        return (
            OperandReference("child_reference", self.child),
            OperandReference("support_reference", self.target),
        )

    target: Reference
    child: Reference
    surface_offset: tuple[ScalarValue, ScalarValue] | None = None

    def lineage(self) -> Lineage:
        """Retain child and support dependencies at a placement boundary."""
        return Lineage(
            self.child.owner,
            tools=(self.target.owner,),
            relation=Relation.ATTACH,
            continuity=Continuity.BOUNDARY,
        )

    def __post_init__(self) -> None:
        """Reject self-attachment and unsupported repeated attachment."""
        if not isinstance(self.target, Reference) or not isinstance(
            self.child, Reference
        ):
            raise ForgeError(
                "INVALID_REFERENCE",
                "Expected two object references.",
                "model_definition",
            )
        if self.target.owner is self.child.owner:
            raise ForgeError(
                "INVALID_REFERENCE",
                "Cannot attach an object to itself.",
                "model_definition",
            )
        if isinstance(self.child.owner.geometry, (AttachmentIR, AlignmentIR)):
            raise ForgeError(
                "UNSUPPORTED_ATTACHMENT",
                "Reattachment is deferred.",
                "model_definition",
            )
        if self.surface_offset is not None:
            if self.target.name in {"origin", "center"} or self.child.name != "bottom":
                raise ForgeError(
                    "INVALID_SURFACE",
                    "On requires a cardinal target and the local bottom.",
                    "model_definition",
                )
            if (
                not isinstance(self.surface_offset, tuple)
                or len(self.surface_offset) != 2
            ):
                raise ForgeError(
                    "INVALID_TRANSLATION",
                    "Expected a local XY offset.",
                    "model_definition",
                )
            x, y = self.surface_offset
            sx, sy, _ = scalar_coordinates(x, y, 0)
            object.__setattr__(self, "surface_offset", (sx, sy))
        if not self.requires_observed_support:
            self.effective_geometry()

    @property
    def requires_observed_support(self) -> bool:
        """Keep composite TOP placement unresolved until topology is observed."""
        return (
            self.surface_offset is not None
            and self.target.name == "top"
            and isinstance(
                self.target.owner.geometry,
                (
                    BooleanIR,
                    HoleIR,
                    PlasticIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    ShellIR,
                    BodyMoveIR,
                    BodyRenameIR,
                    BodyCopyIR,
                ),
            )
            and isinstance(self.child.owner.geometry, (BoxIR, CylinderIR))
        )

    def center_frame(self) -> Frame:
        """Map the canonical child frame to the mating target frame."""
        return self.child.owner.local_frame().mapped(
            self.child.frame(), self._target_frame()
        )

    def origin_position(self) -> XYZ:
        """Move the child's authored constructor origin with its geometry."""
        origin = Frame(self.child.owner.origin_position())
        return origin.mapped(self.child.frame(), self._target_frame()).point

    def orientation_frame(self) -> Frame:
        """Resolve attachment orientation independently of reference coordinates."""
        return self.child.owner.orientation_frame().mapped(
            self.child.orientation_frame(), self.target.orientation_frame().mated()
        )

    def effective_geometry(self) -> PrimitiveIR:
        """Return the transformed primitive supported by the current proof."""
        geometry = self.child.owner.primitive_geometry()
        frame = self.orientation_frame()
        if isinstance(geometry, (ConeIR, TorusIR)):
            raise ForgeError(
                "UNSUPPORTED_ATTACHMENT",
                "Relative attachment of cone and torus datums is not qualified.",
                "model_definition",
            )
        if isinstance(geometry, CylinderIR):
            return CylinderIR(geometry.diameter, geometry.height, Vector(*frame.z))
        if isinstance(geometry, SphereIR):
            return geometry
        axes = (frame.x, frame.y, frame.z)
        if any(
            not math.isclose(max(map(abs, axis)), 1, abs_tol=1e-12) for axis in axes
        ):
            raise ForgeError(
                "UNSUPPORTED_ATTACHMENT",
                "Non-Cartesian box rotation is deferred.",
                "model_definition",
            )
        sizes = (geometry.length, geometry.width, geometry.height)
        # Exact Cartesian permutations: do not introduce dimension rounding.
        world_sizes = tuple(
            sizes[max(range(3), key=lambda j: abs(axes[j][i]))] for i in range(3)
        )
        return BoxIR(*world_sizes)

    def to_dict(self) -> dict[str, object]:
        """Preserve both reference dependencies, not just resolved coordinates."""
        result: dict[str, object] = {
            "type": "attachment",
            "target": self.target.to_dict(),
            "child": self.child.to_dict(),
        }
        if self.surface_offset is not None:
            result["surface_offset"] = [
                dimension_dict(value) for value in self.surface_offset
            ]
        return result

    def _target_frame(self) -> Frame:
        frame = self.target.frame()
        if self.surface_offset is not None:
            x, y = self.surface_offset
            frame = frame.translated(
                frame.vector((literal_dimension(x), literal_dimension(y), 0))
            )
        return frame.mated()


@dataclass(frozen=True)
class AlignmentIR(OperationIR):
    """Align two parallel datum planes without rotating the child."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Keep exact reference identities distinct from material participants."""
        return (
            OperandReference("child_reference", self.child),
            OperandReference("support_reference", self.target),
        )

    target: Reference
    child: Reference

    def lineage(self) -> Lineage:
        """Retain child and support dependencies at a placement boundary."""
        return Lineage(
            self.child.owner,
            tools=(self.target.owner,),
            relation=Relation.ALIGN,
            continuity=Continuity.BOUNDARY,
        )

    def __post_init__(self) -> None:
        """Validate ownership, primitive scope and parallel normals."""
        if (
            not isinstance(self.target, Reference)
            or not isinstance(self.child, Reference)
            or self.target.owner is self.child.owner
            or self.target.name in {"origin", "center"}
            or self.child.name in {"origin", "center"}
        ):
            raise ForgeError(
                "INVALID_REFERENCE",
                "Alignment requires two cardinal datums on distinct objects.",
                "model_definition",
            )
        if isinstance(self.child.owner.geometry, (AttachmentIR, AlignmentIR)):
            raise ForgeError(
                "UNSUPPORTED_ALIGNMENT",
                "Repeated relative placement is deferred.",
                "model_definition",
            )
        if not math.isclose(
            abs(
                dot(self.target.orientation_frame().z, self.child.orientation_frame().z)
            ),
            1.0,
            rel_tol=0.0,
            abs_tol=1e-12,
        ):
            raise ForgeError(
                "INVALID_ALIGNMENT",
                "Alignment requires parallel datum normals.",
                "model_definition",
            )

    def center_frame(self) -> Frame:
        """Translate the canonical child frame along the target normal."""
        return self.child.owner.local_frame().translated(self.displacement())

    def origin_position(self) -> XYZ:
        """Preserve the authored origin relative to the child."""
        return add(self.child.owner.origin_position(), self.displacement())

    def effective_geometry(self) -> PrimitiveIR:
        """Retain the original primitive geometry and orientation."""
        return self.child.owner.primitive_geometry()

    def orientation_frame(self) -> Frame:
        """Retain the child's orientation without resolving its translation."""
        return self.child.owner.orientation_frame()

    def displacement(self) -> XYZ:
        """Project the reference-point difference onto the target normal."""
        target, child = self.target.frame(), self.child.frame()
        return scale(target.z, dot(sub(target.point, child.point), target.z))

    def to_dict(self) -> dict[str, object]:
        """Retain both authored reference snapshots."""
        return {
            "type": "alignment",
            "target": self.target.to_dict(),
            "child": self.child.to_dict(),
        }


@dataclass(frozen=True)
class EdgeModifierIR(SourceOperationIR):
    """One native edge modification and its authored selection."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored selection."""
        return (OperandReference("selection", self.edges),)

    _source_continuity = SourceContinuity.RETAIN

    source: ShapeIR
    size: ScalarValue
    edges: Edges
    kind: Literal["fillet", "chamfer"] = "fillet"
    distance2: ScalarValue | None = None
    flip: bool = False
    tangent_chain: bool = False

    def __post_init__(self) -> None:
        """Validate the source, dimensions and asymmetric chamfer intent."""
        if (
            not isinstance(self.source, ShapeIR)
            or not isinstance(self.edges, Edges)
            or self.kind not in ("fillet", "chamfer")
            or type(self.flip) is not bool
            or type(self.tangent_chain) is not bool
            or (self.kind == "fillet" and self.distance2 is not None)
            or (self.flip and self.distance2 is None)
        ):
            raise ForgeError(
                "INVALID_EDGE_MODIFIER",
                "Expected a shape, selector and valid modifier options.",
                "model_definition",
            )
        for selection in self.edges.constituents():
            if selection.kind == "join_between":
                self.source.join_edge_index(selection)
            if selection.kind == "operation" and (
                self.source.operation_names().count(str(selection.names[0])) != 1
            ):
                raise ForgeError(
                    "INVALID_OPERATION_REFERENCE",
                    "Expected one named operation in receiver history.",
                    "model_definition",
                )
        dimension = "radius" if self.kind == "fillet" else "distance"
        object.__setattr__(
            self, "size", positive_scalar_dimension(self.size, dimension)
        )
        if self.distance2 is not None:
            object.__setattr__(
                self,
                "distance2",
                positive_scalar_dimension(self.distance2, "distance2"),
            )

    def to_dict(self) -> dict[str, object]:
        """Retain modifier intent rather than transient native edge indices."""
        result: dict[str, object] = {
            "type": "edge_modifier",
            "kind": self.kind,
            "source": self.source.to_dict(),
            "size": dimension_dict(self.size),
            "edges": self.edges.to_dict(),
        }
        if self.distance2 is not None:
            result["distance2"] = dimension_dict(self.distance2)
            result["flip"] = self.flip
        if self.tangent_chain:
            result["tangent_chain"] = True
        return result


@dataclass(frozen=True)
class ShellIR(SourceOperationIR):
    """One native inward shell with exact authored cardinal openings."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored selection."""
        return (OperandReference("selection", self.open_faces),)

    source: ShapeIR
    thickness: ScalarValue
    open_faces: tuple[Faces, ...]

    def __post_init__(self) -> None:
        """Validate positive wall thickness and distinct typed openings."""
        if (
            not isinstance(self.source, ShapeIR)
            or not isinstance(self.open_faces, tuple)
            or not self.open_faces
            or not all(face in CARDINAL_FACES for face in self.open_faces)
            or len(set(self.open_faces)) != len(self.open_faces)
        ):
            raise ForgeError(
                "INVALID_SHELL",
                "Expected a shape and distinct nonempty Faces selectors.",
                "model_definition",
            )
        object.__setattr__(
            self, "thickness", positive_scalar_dimension(self.thickness, "thickness")
        )

    def to_dict(self) -> dict[str, object]:
        """Retain the source history, positive length and cardinal openings."""
        return {
            "type": "shell",
            "source": self.source.to_dict(),
            "thickness": dimension_dict(self.thickness),
            "open": [face.value for face in self.open_faces],
        }


@dataclass(frozen=True)
class DraftIR(SourceOperationIR):
    """Tilt selected planar faces about an authored neutral plane."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the selected faces and authored neutral plane."""
        return (
            OperandReference("selection", self.faces),
            OperandReference("plane", self.neutral_plane),
        )

    source: ShapeIR
    angle_deg: ScalarValue = field(metadata={"unit_role": "deg"})
    faces: tuple[Faces | str, ...]
    neutral_plane: Plane | ConstructionPlaneIR
    pull: XYZ | None = None

    def __post_init__(self) -> None:
        """Validate authored selection, signed angle and direction."""
        if (
            not isinstance(self.source, ShapeIR)
            or not isinstance(self.faces, tuple)
            or not self.faces
            or not all(
                (isinstance(face, Faces) and face in CARDINAL_FACES)
                or (isinstance(face, str) and bool(face.strip()))
                for face in self.faces
            )
            or len(set(self.faces)) != len(self.faces)
        ):
            raise ForgeError(
                "INVALID_DRAFT",
                "Expected distinct cardinal faces or authored segment names.",
                "model_definition",
            )
        named = tuple(face for face in self.faces if isinstance(face, str))
        if named:
            self._validate_profile_faces(named)
        angle = self.angle_deg
        value = coordinate(
            scalar_value(angle) if isinstance(angle, ScalarIR) else angle, "angle_deg"
        )
        if not 0 < abs(value) < 90:
            raise ForgeError(
                "INVALID_DRAFT",
                "Draft angle must be nonzero and between -90 and 90 degrees.",
                "model_definition",
            )
        if not isinstance(angle, ScalarIR):
            object.__setattr__(self, "angle_deg", value)
        plane = self.neutral_plane
        if not isinstance(plane, (Plane, ConstructionPlaneIR)) or (
            isinstance(plane, ConstructionPlaneIR) and plane.rotations
        ):
            raise ForgeError(
                "INVALID_DRAFT",
                "Expected a standard or translated standard neutral plane.",
                "model_definition",
            )
        normal = standard_frame(plane if isinstance(plane, Plane) else plane.base).z
        if self.pull is not None:
            if (
                not isinstance(self.pull, tuple)
                or len(self.pull) != 3
                or not all(
                    type(v) in (float, int) and math.isfinite(v) for v in self.pull
                )
                or not math.isclose(math.hypot(*self.pull), 1.0, abs_tol=1e-12)
                or not math.isclose(abs(dot(normal, self.pull)), 1.0, abs_tol=1e-12)
            ):
                raise ForgeError(
                    "INVALID_DRAFT",
                    "Pull must be parallel or opposite to the neutral plane normal.",
                    "model_definition",
                )

    def to_dict(self) -> dict[str, object]:
        """Retain the authored operation and no transient face identities."""
        result: dict[str, object] = {
            "type": "draft",
            "source": self.source.to_dict(),
            "angle_deg": dimension_dict(self.angle_deg),
            "faces": [
                face.value if isinstance(face, Faces) else {"segment": face}
                for face in self.faces
            ],
            "neutral_plane": (
                self.neutral_plane.value
                if isinstance(self.neutral_plane, Plane)
                else self.neutral_plane.to_dict()
            ),
        }
        if self.pull is not None:
            result["pull"] = list(self.pull)
        return result

    def _validate_profile_faces(self, names: tuple[str, ...]) -> None:
        """Require one direct straight contour and exact authored segment names."""
        geometry = self.source.geometry
        if (
            not isinstance(geometry, ExtrudeIR)
            or self.source.position != (0, 0, 0)
            or geometry.through_all
            or geometry.has_extended_extent
            or geometry.profiles is not None
            or geometry.direction is Direction.BOTH
            or isinstance(geometry.distance, tuple)
            or geometry.taper_deg != 0
        ):
            raise ForgeError(
                "INVALID_DRAFT",
                "Named Draft requires one direct finite one-sided contour extrusion.",
                "model_definition",
            )
        profile = geometry.source
        if isinstance(profile, SketchIR):
            if (
                len(profile.entities) != 1
                or not isinstance(profile.plane, Plane)
                or profile.patterns
                or profile.dimensions is not None
                or profile.projections
                or profile.origin is not None
                or profile.rotation is not None
            ):
                raise ForgeError(
                    "INVALID_DRAFT",
                    "Named Draft requires one contour on a standard or offset sketch plane.",
                    "model_definition",
                )
            profile = profile.entities[0]
        if (
            not isinstance(profile, ContourIR)
            or any(vertex.radius is not None for vertex in profile.vertices)
            or not all(
                isinstance(segment, LineSegmentIR) for segment in profile.segments
            )
            or not all(name in profile.segment_names() for name in names)
        ):
            raise ForgeError(
                "INVALID_DRAFT",
                "Named Draft requires exact straight segments of an unrounded contour.",
                "model_definition",
            )


def body_label(name: str | None) -> str | None:
    """Normalize an authored body label, independently of native identity."""
    if name is None:
        return None
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 128:
        raise ForgeError(
            "INVALID_BODY_NAME",
            "Expected a body name of 1 to 128 characters.",
            "model_definition",
        )
    return name.strip()


def split_history(shape: ShapeIR) -> SplitIR | SplitSideIR | None:
    """Identify a partition reached through ordered relative moves."""
    origin = restricted_origin(shape)
    if origin is not None:
        geometry = origin[1].geometry
        if isinstance(geometry, (SplitIR, SplitSideIR)):
            return geometry
    return None


def has_scale_history(shape: ShapeIR) -> bool:
    """Identify a scale within a contiguous same-receiver rigid transform chain."""
    return restricted_material(shape) is RestrictedMaterial.SCALED


def _anchor(value: Anchor | str) -> Anchor:
    try:
        return Anchor(value)
    except (TypeError, ValueError) as error:
        raise ForgeError(
            "INVALID_ANCHOR", "Expected a named bounds anchor.", "model_definition"
        ) from error


def _anchor_offset(geometry: PrimitiveIR, anchor: Anchor) -> XYZ:
    """Resolve a numeric-only frame offset, not a native placement expression."""
    x, y, z = geometry.anchor_offset(anchor)
    return (literal_dimension(x), literal_dimension(y), literal_dimension(z))


def _primitive_cardinal_datum(
    owner: ShapeIR, normal: XYZ, *, snap: bool = True
) -> tuple[ScalarXYZ, Frame] | None:
    geometry = owner.geometry
    if not isinstance(geometry, PrimitiveIR):
        return None
    half = geometry.local_cardinal_half_extents()
    if half is None:
        return None
    basis = owner.orientation_frame().cardinal(normal)
    distance = half[0] if normal[0] else half[1] if normal[1] else half[2]
    return (
        add_xyz(
            owner.primitive_center_coordinates(),
            scale_xyz(distance, basis.z, snap=snap),
        ),
        basis,
    )


def _requires_ordered_literal_move(shape: ShapeIR) -> bool:
    """Classify the existing histories that require an ordered Move."""
    return isinstance(
        shape.geometry,
        (
            BooleanIR,
            ScaleIR,
            BodyMoveIR,
            BodyMirrorIR,
            FeatureMirrorIR,
            BodyCopyIR,
            BodyRenameIR,
            BodyPatternIR,
            EdgeModifierIR,
            ShellIR,
            DraftIR,
            HoleIR,
            PlasticIR,
            BodyRotateIR,
            ExtrudeIR,
            RevolveIR,
            LoftIR,
            SheetBaseIR,
            SheetContourFlangeIR,
            SheetFoldIR,
            SheetEdgeFlangeIR,
            SheetHemIR,
            SheetPathFlangeIR,
            SheetPerforateIR,
        ),
    )


def _move_partition(shape: ShapeIR) -> SplitIR | SplitSideIR | None:
    """Validate the material source shared by both Move authoring paths."""
    partition = split_history(shape)
    if partition is not None and partition.keep is Keep.BOTH:
        raise _split_result_reference()
    if isinstance(shape.geometry, JointCutIR):
        raise _joint_result_reference()
    return partition


def _rigid_datum_operation(
    owner: ShapeIR,
) -> BodyMoveIR | BodyRenameIR | BodyRotateIR | None:
    """Identify the rigid histories that preserve authored datum resolution."""
    geometry = owner.geometry
    if isinstance(geometry, (BodyMoveIR, BodyRenameIR, BodyRotateIR)):
        return geometry
    return None


def _has_extrusion_datum(owner: ShapeIR) -> bool:
    """Find an authored extrusion or loft datum anywhere in a join history."""
    geometry = owner.geometry
    rigid = _rigid_datum_operation(owner)
    if rigid is not None:
        return _has_extrusion_datum(rigid.source)
    if isinstance(geometry, BooleanIR):
        return geometry.operation == "join" and (
            _has_extrusion_datum(geometry.left) or _has_extrusion_datum(geometry.right)
        )
    return isinstance(geometry, (ExtrudeIR, LoftIR))


def _extrusion_datum(owner: ShapeIR, normal: XYZ) -> tuple[ScalarXYZ, Frame]:
    """Resolve the authored frame through supported rigid body history."""
    geometry = owner.geometry
    rigid = _rigid_datum_operation(owner)
    if rigid is not None:
        origin, basis = _extrusion_datum(rigid.source, normal)
        if isinstance(rigid, BodyMoveIR):
            origin = add_xyz(origin, rigid.offset)
        elif isinstance(rigid, BodyRotateIR):
            if any(isinstance(angle, ScalarIR) for angle in rigid.angles):
                raise ForgeError(
                    "UNSUPPORTED_REFERENCE",
                    "Symbolic angular datum orientation is not qualified.",
                    "model_definition",
                )
            x, y, z = rigid.angles
            matrix = rotation_matrix(
                (literal_dimension(x), literal_dimension(y), literal_dimension(z))
            )
            pivot = rigid.source.origin_coordinates()
            relative = add_xyz(origin, negate_xyz(pivot))
            origin = add_xyz(pivot, rotate_xyz(matrix, relative, snap=False))
            basis = Frame(
                x=rotate_vector(matrix, basis.x, snap=False),
                y=rotate_vector(matrix, basis.y, snap=False),
                z=rotate_vector(matrix, basis.z, snap=False),
            )
        return add_xyz(origin, owner.position), basis
    if isinstance(geometry, BooleanIR) and geometry.operation == "join":
        left, basis = _extrusion_datum(geometry.left, normal)
        right, right_basis = _extrusion_datum(geometry.right, normal)
        if basis.z != right_basis.z:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Joined datum operands require matching support normals.",
                "model_definition",
            )
        a = project_xyz(left, basis.z, snap=False)
        b = project_xyz(right, basis.z, snap=False)
        support = maximum_scalar(a, b)
        delta = add_scalar(support, scale_scalar(a, -1))
        origin = add_xyz(left, scale_xyz(delta, basis.z, snap=False))
        return add_xyz(origin, owner.position), basis
    basis = Frame().cardinal(normal)
    if isinstance(geometry, BoxIR):
        primitive_support = _primitive_cardinal_datum(owner, normal, snap=False)
        assert primitive_support is not None
        return primitive_support
    if isinstance(geometry, LoftIR):
        support = geometry.support_extent(normal)
        point = add_xyz(owner.position, scale_xyz(support, normal, snap=False))
        return point, basis
    if (
        not isinstance(geometry, ExtrudeIR)
        or geometry.is_unbounded
        or geometry.has_reference_extent
    ):
        raise ForgeError(
            "UNSUPPORTED_REFERENCE", "Expected a finite extrusion.", "model_definition"
        )
    source = geometry.source
    origin = owner.position
    if isinstance(source, SketchIR):
        if isinstance(source.plane, Plane):
            sketch_frame = source.standard_basis()
            origin = add_xyz(origin, source.standard_origin())
        elif isinstance(source.plane, Reference) and source.plane.is_extrusion_datum:
            support_origin, sketch_frame = source.plane.extrusion_datum()
            origin = add_xyz(origin, support_origin)
        else:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Expected a standard plane or a supported authored extrusion datum.",
                "model_definition",
            )
    else:
        sketch_frame = Frame()
    axis = sketch_frame.z
    projection = dot(normal, axis)
    if abs(projection) == 1:
        lower, upper = geometry.authored_interval()
        extent = upper if projection > 0 else lower
        point = add_xyz(origin, scale_xyz(extent, axis, snap=False))
    elif projection == 0 and (
        abs(dot(normal, sketch_frame.x)) == 1 or abs(dot(normal, sketch_frame.y)) == 1
    ):
        extent = geometry.profile_side_extent(sketch_frame, normal)
        point = add_xyz(origin, scale_xyz(extent, normal, snap=False))
    else:
        raise ForgeError(
            "UNSUPPORTED_REFERENCE",
            "Oblique profile support is not qualified.",
            "model_definition",
        )
    return point, basis


def _joint_result_reference() -> ForgeError:
    return ForgeError(
        "UNSUPPORTED_REFERENCE",
        "A joint material result has no single body datum.",
        "model_definition",
    )


def _split_result_reference() -> ForgeError:
    return ForgeError(
        "INVALID_SPLIT",
        "Split material result is terminal and has no single body datum.",
        "model_definition",
    )


def _scale_pivot_relative(shape: ShapeIR, pivot: ScalePivot) -> ScalarXYZ:
    """Propagate a point relative to the authored origin, not a rigid frame."""
    geometry = shape.geometry
    if isinstance(geometry, BodyMoveIR):
        return _scale_pivot_relative(geometry.source, pivot)
    if isinstance(geometry, BodyRotateIR):
        return rotate_relative_point(
            _scale_pivot_relative(geometry.source, pivot), geometry.angles
        )
    if isinstance(geometry, ScaleIR):
        x, y, z = _scale_pivot_relative(geometry.source, pivot)
        fx, fy, fz = geometry.factors()
        return (
            scale_length_by(x, fx),
            scale_length_by(y, fy),
            scale_length_by(z, fz),
        )
    if not isinstance(geometry, (BoxIR, CylinderIR, SphereIR, TorusIR)):
        raise _invalid_scale("Associated pivots require a stable symmetric primitive.")
    delta = negate_xyz(geometry.anchor_offset(_anchor(shape.anchor)))
    if pivot.kind == "center":
        return delta
    if not isinstance(geometry, BoxIR) or pivot.anchor is None:
        raise _invalid_scale("Material vertex pivots require an original Box.")
    return add_xyz(delta, geometry.anchor_offset(pivot.anchor))


def _invalid_scale(message: str) -> ForgeError:
    return ForgeError("INVALID_SCALE", message, "model_definition")


def _scale_result_reference() -> ForgeError:
    return _invalid_scale(
        "Scale history supports only ordered Scale, Move and Rotate operations."
    )
