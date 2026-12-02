"""Immutable common geometry and placement contract."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from enum import Enum
from typing import Literal

from forge.ir.box import BoxIR
from forge.ir.cone import ConeIR
from forge.ir.cylinder import CylinderIR
from forge.ir.dimensions import (
    dimension_dict,
    literal_dimension,
    positive_scalar_dimension,
)
from forge.ir.extrude import ExtrudeIR
from forge.ir.scalar import ScalarIR, add_scalar, scalar_value, scale_scalar
from forge.ir.sketch import ContourIR, SketchIR
from forge.ir.sphere import SphereIR
from forge.ir.torus import TorusIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis, Edges, Faces, Plane, Vector
from forge.shared.geometry.frame import XYZ, Frame, add, cross, dot, scale, sub

ScalarValue = float | ScalarIR
ScalarXYZ = tuple[ScalarValue, ScalarValue, ScalarValue]
PrimitiveIR = BoxIR | ConeIR | CylinderIR | SphereIR | TorusIR


@dataclass(frozen=True)
class ShapeIR:
    """One primitive or composite geometry with local XYZ position."""

    geometry: (
        PrimitiveIR
        | ExtrudeIR
        | BooleanIR
        | BodyMoveIR
        | BodyMirrorIR
        | BodyCopyIR
        | BodyRenameIR
        | BodyPatternIR
        | EdgeModifierIR
        | HoleIR
        | BodyRotateIR
        | AttachmentIR
        | AlignmentIR
    )
    position: tuple[float, float, float] = (0, 0, 0)
    anchor: Anchor | str = Anchor.CENTER
    name: str | None = None
    feature_name: str | None = None

    def __post_init__(self) -> None:
        """Validate geometry and normalize placement."""
        if not isinstance(
            self.geometry,
            (
                PrimitiveIR,
                ExtrudeIR,
                BooleanIR,
                BodyMoveIR,
                BodyMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                HoleIR,
                BodyRotateIR,
                AttachmentIR,
                AlignmentIR,
            ),
        ):
            raise ForgeError(
                "INVALID_GEOMETRY", "Expected typed geometry.", "model_definition"
            )
        object.__setattr__(self, "name", body_label(self.name))
        if self.feature_name is not None:
            if not isinstance(self.geometry, HoleIR) and (
                not isinstance(self.geometry, BooleanIR)
                or self.geometry.operation != "cut"
            ):
                raise ForgeError(
                    "INVALID_FEATURE", "Expected one cut.", "model_definition"
                )
            body_label(self.feature_name)
        anchor = _anchor(self.anchor)
        if (
            isinstance(
                self.geometry,
                (
                    BooleanIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    HoleIR,
                    BodyRotateIR,
                    AttachmentIR,
                    AlignmentIR,
                    ExtrudeIR,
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
            (_coordinate(x, "x"), _coordinate(y, "y"), _coordinate(z, "z")),
        )

    def translated(self, x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ShapeIR:
        """Return the same geometry at a relative displacement."""
        offset = _scalar_coordinates(x, y, z)
        if any(isinstance(value, ScalarIR) for value in offset):
            return ShapeIR(BodyMoveIR(self, offset), name=self.name)
        if isinstance(
            self.geometry,
            (
                BooleanIR,
                BodyMoveIR,
                BodyMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                HoleIR,
                BodyRotateIR,
                ExtrudeIR,
            ),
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
        angles = _scalar_rotation_angles(x, y, z)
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
        authored = _scalar_coordinates(x, y, z)
        primitive = self
        while isinstance(primitive.geometry, BodyMoveIR):
            primitive = primitive.geometry.source
        if isinstance(primitive.geometry, PrimitiveIR):
            selected = primitive.anchor if anchor is None else _anchor(anchor)
            wanted = authored
            if selected is not primitive.anchor:
                own = _primitive_anchor_offset(
                    primitive.geometry, _anchor(primitive.anchor)
                )
                chosen = _primitive_anchor_offset(primitive.geometry, _anchor(selected))
                wanted = _sum_coordinates(
                    _sum_coordinates(authored, own), _negative_coordinates(chosen)
                )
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
                *_sum_coordinates(
                    wanted, _negative_coordinates(self.origin_coordinates())
                )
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
        return self.translated(
            *_sum_coordinates(authored, _negative_coordinates(datum))
        )

    def origin_position(self) -> XYZ:
        """Resolve a numeric authored origin for operations requiring a rigid frame."""
        x, y, z = self.origin_coordinates()
        return (literal_dimension(x), literal_dimension(y), literal_dimension(z))

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the authored origin through ordered symbolic body moves."""
        geometry = self.geometry
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return add(geometry.origin_position(), self.position)
        if isinstance(geometry, BooleanIR):
            return _sum_coordinates(geometry.left.origin_coordinates(), self.position)
        if isinstance(
            geometry,
            (
                BodyCopyIR,
                BodyRenameIR,
                BodyRotateIR,
                BodyPatternIR,
                EdgeModifierIR,
                HoleIR,
            ),
        ):
            return _sum_coordinates(geometry.source.origin_coordinates(), self.position)
        if isinstance(geometry, BodyMirrorIR):
            return _sum_coordinates(geometry.origin_coordinates(), self.position)
        if isinstance(geometry, BodyMoveIR):
            return _sum_coordinates(
                _sum_coordinates(geometry.source.origin_coordinates(), geometry.offset),
                self.position,
            )
        return self.position

    def center_position(self) -> tuple[float, float, float]:
        """Resolve the centered geometry position without backend knowledge."""
        if isinstance(self.geometry, (AttachmentIR, AlignmentIR)):
            return self.local_frame().point
        if (
            isinstance(
                self.geometry,
                (
                    BooleanIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    HoleIR,
                    BodyRotateIR,
                    ExtrudeIR,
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
        dx, dy, dz = _primitive_anchor_offset(geometry, _anchor(self.anchor))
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
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            return geometry.orientation_frame()
        if isinstance(
            geometry,
            (
                BooleanIR,
                BodyMoveIR,
                BodyMirrorIR,
                BodyCopyIR,
                BodyRenameIR,
                BodyPatternIR,
                EdgeModifierIR,
                HoleIR,
                BodyRotateIR,
                ExtrudeIR,
            ),
        ):
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Composite references are deferred.",
                "model_definition",
            )
        if isinstance(geometry, (ConeIR, CylinderIR)):
            axis = geometry.axis
            if isinstance(axis, str):
                axis = Axis(axis)
            return Frame.from_axis((0, 0, 0), axis.unit_vector())
        return Frame()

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
        return result


@dataclass(frozen=True)
class BooleanIR:
    """Composite geometry with an ordered target and tool Shape."""

    left: ShapeIR
    right: ShapeIR
    operation: Literal["join", "cut", "intersect"] = "join"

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
            and right.through_all
            and (
                self.operation != "cut"
                or not isinstance(right.source, SketchIR)
                or not isinstance(right.source.plane, Face)
                or right.source.plane.owner is not self.left
                or self.right.position != (0, 0, 0)
            )
        ):
            raise ForgeError(
                "INVALID_EXTRUDE",
                "Through-all requires subtraction from its exact support body.",
                "model_definition",
            )

    def to_dict(self) -> dict[str, object]:
        """Preserve the authored dependency tree."""
        return {
            "type": "boolean",
            "operation": self.operation,
            "left": self.left.to_dict(),
            "right": self.right.to_dict(),
        }


@dataclass(frozen=True)
class BodyMoveIR:
    """An ordered relative translation of a previously constructed body."""

    source: ShapeIR
    offset: ScalarXYZ

    def __post_init__(self) -> None:
        """Validate source and preserve an ordered symbolic or literal displacement."""
        if not isinstance(self.offset, tuple) or len(self.offset) != 3:
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected XYZ offset.", "model_definition"
            )
        if not isinstance(self.source, ShapeIR) or (
            not any(isinstance(value, ScalarIR) for value in self.offset)
            and not isinstance(
                self.source.geometry,
                (
                    BooleanIR,
                    BodyMoveIR,
                    BodyMirrorIR,
                    BodyCopyIR,
                    BodyRenameIR,
                    BodyPatternIR,
                    EdgeModifierIR,
                    HoleIR,
                    BodyRotateIR,
                    ExtrudeIR,
                ),
            )
        ):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected a composite body.", "model_definition"
            )
        x, y, z = self.offset
        offset = _scalar_coordinates(x, y, z)
        if offset == (0, 0, 0):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected nonzero offset.", "model_definition"
            )
        object.__setattr__(self, "offset", offset)

    def to_dict(self) -> dict[str, object]:
        """Retain the source history and relative displacement."""
        return {
            "type": "body_move",
            "source": self.source.to_dict(),
            "offset": [dimension_dict(value) for value in self.offset],
        }


@dataclass(frozen=True)
class BodyMirrorIR:
    """An ordered reflection of one previously constructed body."""

    source: ShapeIR
    plane: Plane

    def __post_init__(self) -> None:
        """Validate one shape and an explicit named plane."""
        if not isinstance(self.source, ShapeIR) or not isinstance(self.plane, Plane):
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
            "plane": self.plane.value,
        }


@dataclass(frozen=True)
class BodyCopyIR:
    """An independent native copy of an authored source body."""

    source: ShapeIR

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
class BodyRenameIR:
    """A native body rename retaining its source geometry."""

    source: ShapeIR
    name: str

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
class BodyRotateIR:
    """Ordered rigid body rotation about the source's authored origin."""

    source: ShapeIR
    angles: ScalarXYZ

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
        angles = _scalar_rotation_angles(x, y, z)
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
class BodyPatternIR:
    """Repeat one body or one explicitly named operation in its history."""

    source: ShapeIR
    kind: Literal["linear", "rectangular", "circular", "path"]
    counts: tuple[ScalarValue, ...]
    spacing: tuple[ScalarValue, ...]
    direction: XYZ
    direction2: XYZ | None = None
    angle: ScalarValue = 360
    alignment: tuple[str, ...] = ("start",)
    reversed: tuple[bool, ...] = (False,)
    feature: str | None = None
    path: SketchIR | None = None

    def __post_init__(self) -> None:
        """Validate original-inclusive quantities and one source history."""
        axes = 2 if self.kind == "rectangular" else 1
        if (
            self.kind not in ("linear", "rectangular", "circular", "path")
            or len(self.counts) != axes
            or len(self.spacing) != (0 if self.kind == "circular" else axes)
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
        counts = [float(scalar_value(v)) for v in self.counts]
        if (
            any(not math.isfinite(v) or not v.is_integer() or v < 1 for v in counts)
            or not 2 <= math.prod(counts) <= 500
            or any(
                not math.isfinite(scalar_value(v)) or scalar_value(v) <= 0
                for v in self.spacing
            )
            or not 0 < abs(scalar_value(self.angle)) <= 360
        ):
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
        if self.feature is not None:
            self.feature_source()

    def feature_source(self) -> ShapeIR:
        """Resolve the unique named cut on the left-hand history."""
        source = self.source
        matches = []
        while True:
            if source.feature_name == self.feature:
                matches.append(source)
            if isinstance(source.geometry, BooleanIR):
                source = source.geometry.left
            elif isinstance(source.geometry, HoleIR):
                source = source.geometry.source
            else:
                break
        if self.feature is None or len(matches) != 1:
            raise ForgeError(
                "INVALID_FEATURE",
                "Expected one named cut in the source history.",
                "model_definition",
            )
        return matches[0]

    def to_dict(self) -> dict[str, object]:
        """Serialize authored pattern quantities, never native IDs."""
        result: dict[str, object] = {
            "type": "body_pattern",
            "source": self.source.to_dict(),
            "kind": self.kind,
            "counts": [dimension_dict(v) for v in self.counts],
            "spacing": [dimension_dict(v) for v in self.spacing],
            "direction": list(self.direction),
            "direction2": None if self.direction2 is None else list(self.direction2),
            "angle": dimension_dict(self.angle),
            "alignment": list(self.alignment),
            "reversed": list(self.reversed),
            "feature": self.feature,
        }
        if self.path is not None:
            result["path"] = self.path.to_dict()
        return result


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
                "Expected a Shape and a cardinal Faces value.",
                "model_definition",
            )


@dataclass(frozen=True)
class Reference:
    """An object-owned named datum; its frame follows the owner snapshot."""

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

    def orientation_frame(self) -> Frame:
        """Resolve only the orientation of a named datum."""
        center = self.owner.orientation_frame()
        if self.name in {"origin", "center"}:
            return center
        normal = {
            "top": (0, 0, 1),
            "bottom": (0, 0, -1),
            "left": (-1, 0, 0),
            "right": (1, 0, 0),
            "front": (0, -1, 0),
            "back": (0, 1, 0),
        }[self.name]
        tangent = center.y if normal[0] else center.x
        z = center.vector(normal)
        return Frame((0, 0, 0), tangent, cross(z, tangent), z)

    def frame(self) -> Frame:
        """Resolve the point and outward-facing frame from the owner."""
        center = self.owner.local_frame()
        if self.name == "origin":
            return Frame(self.owner.origin_position(), center.x, center.y, center.z)
        if self.name == "center":
            return center
        geometry = self.owner.geometry
        if isinstance(geometry, (AttachmentIR, AlignmentIR)):
            geometry = geometry.child.owner.geometry
        if isinstance(geometry, BoxIR):
            half = (
                literal_dimension(geometry.length) / 2,
                literal_dimension(geometry.width) / 2,
                literal_dimension(geometry.height) / 2,
            )
        elif isinstance(geometry, CylinderIR):
            half = (
                literal_dimension(geometry.diameter) / 2,
                literal_dimension(geometry.diameter) / 2,
                literal_dimension(geometry.height) / 2,
            )
        elif isinstance(geometry, SphereIR):
            half = (literal_dimension(geometry.radius),) * 3
        else:
            raise ForgeError(
                "UNSUPPORTED_REFERENCE",
                "Expected a primitive datum.",
                "model_definition",
            )
        normal = {
            "top": (0, 0, 1),
            "bottom": (0, 0, -1),
            "left": (-1, 0, 0),
            "right": (1, 0, 0),
            "front": (0, -1, 0),
            "back": (0, 1, 0),
        }[self.name]
        point = add(
            center.point,
            center.vector(
                (normal[0] * half[0], normal[1] * half[1], normal[2] * half[2])
            ),
        )
        tangent = center.y if normal[0] else center.x
        z = center.vector(normal)
        return Frame(point, tangent, cross(z, tangent), z)

    def to_dict(self) -> dict[str, object]:
        """Serialize the semantic reference and its immutable owner."""
        return {"owner": self.owner.to_dict(), "name": self.name}


@dataclass(frozen=True)
class AttachmentIR:
    """Position and orient a child primitive using two owned references."""

    target: Reference
    child: Reference
    surface_offset: tuple[float, float] | None = None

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
            object.__setattr__(
                self, "surface_offset", (_coordinate(x, "x"), _coordinate(y, "y"))
            )
        self.effective_geometry()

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
            result["surface_offset"] = list(self.surface_offset)
        return result

    def _target_frame(self) -> Frame:
        frame = self.target.frame()
        if self.surface_offset is not None:
            x, y = self.surface_offset
            frame = frame.translated(frame.vector((x, y, 0)))
        return frame.mated()


@dataclass(frozen=True)
class AlignmentIR:
    """Align two parallel datum planes without rotating the child."""

    target: Reference
    child: Reference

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
class EdgeModifierIR:
    """One native edge modification and its authored selection."""

    source: ShapeIR
    size: ScalarValue
    edges: Edges
    kind: Literal["fillet", "chamfer"] = "fillet"
    distance2: ScalarValue | None = None
    flip: bool = False

    def __post_init__(self) -> None:
        """Validate the source, dimensions and asymmetric chamfer intent."""
        if (
            not isinstance(self.source, ShapeIR)
            or not isinstance(self.edges, Edges)
            or self.kind not in ("fillet", "chamfer")
            or type(self.flip) is not bool
            or (self.kind == "fillet" and self.distance2 is not None)
            or (self.flip and self.distance2 is None)
        ):
            raise ForgeError(
                "INVALID_EDGE_MODIFIER",
                "Expected a shape, selector and valid modifier options.",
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
        return result


class Depth(Enum):
    """Extent of a target-dependent hole."""

    THROUGH_ALL = "through_all"


@dataclass(frozen=True)
class CounterboreIR:
    """Cylindrical recess dimensions for a drilled hole."""

    diameter: ScalarValue
    depth: ScalarValue

    def __post_init__(self) -> None:
        """Validate positive recess dimensions."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "counterbore_d")
        )
        object.__setattr__(
            self, "depth", positive_scalar_dimension(self.depth, "counterbore_depth")
        )

    def to_dict(self) -> dict[str, object]:
        """Retain the recess dimensions."""
        return {
            "type": "counterbore",
            "diameter": dimension_dict(self.diameter),
            "depth": dimension_dict(self.depth),
        }


@dataclass(frozen=True)
class CountersinkIR:
    """Conical recess diameter and included angle in degrees."""

    diameter: ScalarValue
    angle: ScalarValue

    def __post_init__(self) -> None:
        """Validate the initial diameter and included angle."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "countersink_d")
        )
        angle = positive_scalar_dimension(self.angle, "countersink_angle")
        if scalar_value(angle) >= 180:
            raise ForgeError(
                "INVALID_HOLE",
                "Expected an angle below 180 degrees.",
                "model_definition",
            )
        object.__setattr__(self, "angle", angle)

    def to_dict(self) -> dict[str, object]:
        """Retain the recess diameter and included angle."""
        return {
            "type": "countersink",
            "diameter": dimension_dict(self.diameter),
            "angle": dimension_dict(self.angle),
        }


@dataclass(frozen=True)
class HoleThreadIR:
    """Native tapped-hole designation and optional modeled groove."""

    thread: str
    hand: Literal["right", "left"] = "right"
    depth: ScalarValue | None = None
    modeled: bool = False
    ease_out: ScalarValue | Literal["standard", "short"] | None = None

    def __post_init__(self) -> None:
        """Validate thread options independent of the native standard table."""
        if (
            not isinstance(self.thread, str)
            or not self.thread.strip()
            or self.hand not in ("right", "left")
            or type(self.modeled) is not bool
        ):
            raise ForgeError(
                "INVALID_HOLE", "Invalid tapped-hole options.", "model_definition"
            )
        if self.depth is not None:
            object.__setattr__(
                self, "depth", positive_scalar_dimension(self.depth, "thread_depth")
            )
        if self.ease_out is not None:
            if not self.modeled:
                raise ForgeError(
                    "INVALID_HOLE",
                    "Ease-out requires modeled thread.",
                    "model_definition",
                )
            if isinstance(self.ease_out, str):
                if self.ease_out not in ("standard", "short"):
                    raise ForgeError(
                        "INVALID_HOLE", "Unknown thread ease-out.", "model_definition"
                    )
            else:
                object.__setattr__(
                    self,
                    "ease_out",
                    positive_scalar_dimension(self.ease_out, "ease_out"),
                )

    def to_dict(self) -> dict[str, object]:
        """Retain the authored thread and groove options."""
        return {
            "type": "threaded",
            "thread": self.thread,
            "hand": self.hand,
            "depth": None if self.depth is None else dimension_dict(self.depth),
            "modeled": self.modeled,
            "ease_out": (
                self.ease_out
                if isinstance(self.ease_out, str) or self.ease_out is None
                else dimension_dict(self.ease_out)
            ),
        }


@dataclass(frozen=True)
class HoleIR:
    """Ordered drilling operation on exactly one source body."""

    source: ShapeIR
    diameter: ScalarValue | None
    depth: ScalarValue | Depth
    entry: ScalarXYZ
    direction: XYZ | None
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None = None
    face: Face | None = None

    def __post_init__(self) -> None:
        """Validate initial dimensions and retain symbolic entry coordinates."""
        if not isinstance(self.source, ShapeIR):
            raise ForgeError(
                "INVALID_HOLE", "Expected one receiver body.", "model_definition"
            )
        if self.diameter is not None:
            object.__setattr__(
                self, "diameter", positive_scalar_dimension(self.diameter, "diameter")
            )
        elif not isinstance(self.options, HoleThreadIR):
            raise ForgeError(
                "INVALID_HOLE", "Expected a drill diameter.", "model_definition"
            )
        if not isinstance(self.depth, Depth):
            object.__setattr__(
                self, "depth", positive_scalar_dimension(self.depth, "depth")
            )
        object.__setattr__(self, "entry", _scalar_coordinates(*self.entry))
        if self.face is not None and (
            not isinstance(self.face, Face) or self.face.owner is not self.source
        ):
            raise ForgeError(
                "INVALID_HOLE", "Expected the exact receiver face.", "model_definition"
            )
        if self.direction is not None:
            object.__setattr__(self, "direction", Vector(*self.direction).unit_vector())
        elif self.face is None:
            raise ForgeError(
                "INVALID_HOLE",
                "Absolute placement needs a direction.",
                "model_definition",
            )
        options = self.options
        if isinstance(options, (CounterboreIR, CountersinkIR)):
            if self.diameter is None or scalar_value(options.diameter) <= scalar_value(
                self.diameter
            ):
                raise ForgeError(
                    "INVALID_HOLE",
                    "Recess diameter must exceed drill diameter.",
                    "model_definition",
                )
        if isinstance(options, CounterboreIR) and not isinstance(self.depth, Depth):
            if scalar_value(options.depth) >= scalar_value(self.depth):
                raise ForgeError(
                    "INVALID_HOLE",
                    "Counterbore depth must be less than drill depth.",
                    "model_definition",
                )
        if isinstance(options, HoleThreadIR) and options.depth is not None:
            if not isinstance(self.depth, Depth) and scalar_value(
                options.depth
            ) > scalar_value(self.depth):
                raise ForgeError(
                    "INVALID_HOLE", "Thread exceeds drill depth.", "model_definition"
                )
        if options is not None and not isinstance(
            options, (CounterboreIR, CountersinkIR, HoleThreadIR)
        ):
            raise ForgeError(
                "INVALID_HOLE", "Expected typed hole options.", "model_definition"
            )

    def to_dict(self) -> dict[str, object]:
        """Retain the receiver, entry and dimensions, not backend identifiers."""
        result: dict[str, object] = {
            "type": "hole",
            "source": self.source.to_dict(),
            "diameter": (
                None if self.diameter is None else dimension_dict(self.diameter)
            ),
            "depth": (
                self.depth.value
                if isinstance(self.depth, Depth)
                else dimension_dict(self.depth)
            ),
            "entry": [dimension_dict(value) for value in self.entry],
            "direction": None if self.direction is None else list(self.direction),
            "options": None if self.options is None else self.options.to_dict(),
        }
        if self.face is not None:
            result["face"] = self.face.selector.value
            if self.face.local:
                result["face_frame"] = "local"
        return result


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


def _anchor(value: Anchor | str) -> Anchor:
    try:
        return Anchor(value)
    except (TypeError, ValueError) as error:
        raise ForgeError(
            "INVALID_ANCHOR", "Expected a named bounds anchor.", "model_definition"
        ) from error


def _anchor_offset(geometry: PrimitiveIR, anchor: Anchor) -> XYZ:
    """Resolve a numeric-only frame offset, not a native placement expression."""
    x, y, z = _primitive_anchor_offset(geometry, anchor)
    return (literal_dimension(x), literal_dimension(y), literal_dimension(z))


def _primitive_anchor_offset(geometry: PrimitiveIR, anchor: Anchor) -> ScalarXYZ:
    """Calculate the oriented bounds offset as backend-neutral scalar values."""
    extents: ScalarXYZ
    if isinstance(geometry, BoxIR):
        extents = (
            scale_scalar(geometry.length, 0.5),
            scale_scalar(geometry.width, 0.5),
            scale_scalar(geometry.height, 0.5),
        )
    elif isinstance(geometry, SphereIR):
        extents = (geometry.radius,) * 3
    elif isinstance(geometry, TorusIR):
        outer = add_scalar(geometry.major, geometry.minor)
        extents = (outer, outer, geometry.minor)
    elif isinstance(geometry, ConeIR):
        x, y, z = geometry.support_intervals()
        extents = (
            scale_scalar(add_scalar(x[1], scale_scalar(x[0], -1)), 0.5),
            scale_scalar(add_scalar(y[1], scale_scalar(y[0], -1)), 0.5),
            scale_scalar(add_scalar(z[1], scale_scalar(z[0], -1)), 0.5),
        )
    else:
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        ux, uy, uz = axis.unit_vector()
        extents = (
            add_scalar(
                scale_scalar(geometry.height, abs(ux) / 2),
                scale_scalar(geometry.diameter, math.hypot(uy, uz) / 2),
            ),
            add_scalar(
                scale_scalar(geometry.height, abs(uy) / 2),
                scale_scalar(geometry.diameter, math.hypot(ux, uz) / 2),
            ),
            add_scalar(
                scale_scalar(geometry.height, abs(uz) / 2),
                scale_scalar(geometry.diameter, math.hypot(ux, uy) / 2),
            ),
        )
    sx, sy, sz = anchor.vector
    return (
        scale_scalar(extents[0], sx),
        scale_scalar(extents[1], sy),
        scale_scalar(extents[2], sz),
    )


def _sum_coordinates(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    return (
        add_scalar(a[0], b[0]),
        add_scalar(a[1], b[1]),
        add_scalar(a[2], b[2]),
    )


def _negative_coordinates(a: ScalarXYZ) -> ScalarXYZ:
    return (
        scale_scalar(a[0], -1),
        scale_scalar(a[1], -1),
        scale_scalar(a[2], -1),
    )


def _coordinate(value: float, name: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        offset = math.nan
    else:
        try:
            offset = float(value)
        except OverflowError:
            offset = math.nan
    if not math.isfinite(offset):
        raise ForgeError(
            "INVALID_TRANSLATION",
            f"Translation offset {name} must be a finite int or float (not bool).",
            "model_definition",
            details={"coordinate": name},
        )
    return offset


def _scalar_coordinates(x: ScalarValue, y: ScalarValue, z: ScalarValue) -> ScalarXYZ:
    def checked(value: ScalarValue, name: str) -> ScalarValue:
        if isinstance(value, ScalarIR):
            _coordinate(scalar_value(value), name)
            return value
        return _coordinate(value, name)

    return checked(x, "x"), checked(y, "y"), checked(z, "z")


def _scalar_rotation_angles(
    x: ScalarValue, y: ScalarValue, z: ScalarValue
) -> ScalarXYZ:
    try:
        return _scalar_coordinates(x, y, z)
    except ForgeError as error:
        raise ForgeError(
            "INVALID_ROTATION",
            "Rotation angles must be finite numeric degrees (not bool).",
            "model_definition",
        ) from error
