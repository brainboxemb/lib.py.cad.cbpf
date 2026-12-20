"""Immutable sketch ownership and compatibility exports for profile intent."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, coordinate, scalar_coordinates
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.operations.history import OperationCollection, OrderedOperationCollection
from cbpf.ir.operations.profile import Boolean2DIR, Move2DIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
)
from cbpf.ir.primitives2d.profile import Entity2DIR
from cbpf.ir.primitives2d.rectangle import Rectangle2DIR
from cbpf.ir.primitives2d.regular_polygon import RegularPolygon2DIR
from cbpf.ir.primitives2d.rounded_rectangle import RoundedRectangle2DIR
from cbpf.ir.primitives2d.slot import CurvedSlot2DIR, StraightSlot2DIR
from cbpf.ir.primitives2d.text import Text2DIR
from cbpf.ir.scalar import scale_scalar
from cbpf.ir.sketch_dimensions import SketchDimensionsIR
from cbpf.ir.sketch_pattern import SketchOperationIR
from cbpf.ir.sketch_reference import SketchProjectionIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, Frame
from cbpf.shared.geometry.plane import Plane, standard_frame
from cbpf.shared.geometry.rotation import rotation_matrix

if TYPE_CHECKING:
    from cbpf.ir.shape import Face, Reference

__all__ = [
    "ArcThroughSegmentIR",
    "Boolean2DIR",
    "Circle2DIR",
    "CurvedSlot2DIR",
    "Ellipse2DIR",
    "LineSegmentIR",
    "Shape2DIR",
    "Move2DIR",
    "PathIR",
    "PathVertexIR",
    "Rectangle2DIR",
    "RegularPolygon2DIR",
    "RoundedRectangle2DIR",
    "Entity2DIR",
    "SketchIR",
    "StraightSlot2DIR",
    "Text2DIR",
]


@dataclass(frozen=True)
class SketchIR:
    """One named sketch containing ordered authored entities.

    Entity identity is its index within this immutable owner, including open paths.
    """

    name: str
    plane: Plane | ConstructionPlaneIR | Reference | Face
    entities: tuple[Shape2DIR, ...]
    patterns: tuple[SketchOperationIR, ...] = ()
    offset: ScalarValue = 0
    origin: ScalarXYZ | None = None
    rotation: XYZ | None = None
    dimensions: SketchDimensionsIR | None = None
    projections: tuple[SketchProjectionIR, ...] = ()

    def __post_init__(self) -> None:
        """Validate sketch metadata and immutable entity collection."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_SKETCH", "Expected a sketch name.", "model_definition"
            )
        from cbpf.ir.shape import Face, Reference

        if not isinstance(self.plane, (Plane, ConstructionPlaneIR, Reference, Face)):
            raise ForgeError(
                "INVALID_SKETCH",
                "Expected a Plane, object datum or Face.",
                "model_definition",
            )
        offset = scalar_coordinates(self.offset, 0, 0)[0]
        if offset != 0 and not isinstance(self.plane, Plane):
            raise ForgeError(
                "INVALID_SKETCH",
                "Offset requires a standard Plane.",
                "model_definition",
            )
        object.__setattr__(self, "offset", offset)
        if self.origin is not None or self.rotation is not None:
            if not isinstance(self.plane, Plane) or offset != 0:
                raise ForgeError(
                    "INVALID_SKETCH",
                    "Origin and rotation require a standard Plane without offset.",
                    "model_definition",
                )
        if self.origin is not None:
            if not isinstance(self.origin, tuple) or len(self.origin) != 3:
                raise ForgeError(
                    "INVALID_SKETCH", "Expected an XYZ origin.", "model_definition"
                )
            object.__setattr__(self, "origin", scalar_coordinates(*self.origin))
        if self.rotation is not None:
            if not isinstance(self.rotation, tuple) or len(self.rotation) != 3:
                raise ForgeError(
                    "INVALID_SKETCH", "Expected XYZ rotation.", "model_definition"
                )
            x, y, z = self.rotation
            object.__setattr__(
                self,
                "rotation",
                (coordinate(x, "x"), coordinate(y, "y"), coordinate(z, "z")),
            )
        if not isinstance(self.entities, tuple) or not all(
            isinstance(entity, Shape2DIR) and entity.entity_geometry() is not None
            for entity in self.entities
        ):
            raise ForgeError(
                "INVALID_SKETCH", "Expected typed entities.", "model_definition"
            )

        open_paths = tuple(
            entity
            for entity in self.entities
            if isinstance(entity, PathIR) and not entity.closed
        )
        if open_paths and (
            len(self.entities) != 1
            or self.patterns
            or not isinstance(self.plane, Plane)
            or self.origin is not None
            or self.rotation is not None
        ):
            raise ForgeError(
                "INVALID_SKETCH",
                "Open chain requires a standalone unmixed sketch.",
                "model_definition",
            )

        if not isinstance(self.patterns, tuple):
            raise ForgeError(
                "INVALID_SKETCH_PATTERN",
                "Expected immutable operations.",
                "model_definition",
            )
        for index, pattern in enumerate(self.patterns):
            if not isinstance(pattern, SketchOperationIR):
                raise ForgeError(
                    "INVALID_SKETCH_PATTERN",
                    "Expected typed pattern.",
                    "model_definition",
                )
            source = pattern.source.resolve(self.entities, self.patterns, before=index)
            pattern.validate_source(source)

        if (
            self.open_path is not None
            and self.dimensions is None
            and any(
                isinstance(segment, ArcThroughSegmentIR)
                for segment in self.open_path.segments
            )
        ):
            raise ForgeError(
                "INVALID_SKETCH_DIMENSION",
                "Open three-point arcs require explicit related seeds.",
                "model_definition",
            )

        if not isinstance(self.projections, tuple) or not all(
            isinstance(item, SketchProjectionIR) for item in self.projections
        ):
            raise ForgeError(
                "INVALID_SKETCH_REFERENCE",
                "Expected typed projections.",
                "model_definition",
            )
        if self.projections:
            if (
                not isinstance(self.plane, Plane)
                or self.offset != 0
                or self.origin is not None
                or self.rotation is not None
                or self.patterns
                or self.open_path is not None
                or len(self.entities) != 1
                or not isinstance(self.entity_geometry(0), Circle2DIR)
                or any(item.sketch.plane is not self.plane for item in self.projections)
            ):
                raise ForgeError(
                    "INVALID_SKETCH_REFERENCE",
                    "Projection requires one receiving circle on the same standard plane.",
                    "model_definition",
                )
            keys = {(id(item.source), item.reference) for item in self.projections}
            if len(keys) != len(self.projections):
                raise ForgeError(
                    "INVALID_SKETCH_REFERENCE",
                    "Duplicate sketch projection.",
                    "model_definition",
                )
        if self.dimensions is not None:
            if not isinstance(self.dimensions, SketchDimensionsIR):
                raise ForgeError(
                    "INVALID_SKETCH_DIMENSION",
                    "Expected typed dimensions.",
                    "model_definition",
                )
            self.dimensions.validate(self)

    @property
    def open_path(self) -> PathIR | None:
        """Derive the open role from the single original entity."""
        if len(self.entities) == 1:
            entity = self.entities[0]
            if isinstance(entity, PathIR) and not entity.closed:
                return entity
        return None

    @property
    def operations(self) -> OperationCollection[SketchOperationIR]:
        """Expose the exact ordered authored sketch operations."""
        return OrderedOperationCollection(self.patterns)

    def entity_source(self, index: int) -> Shape2DIR:
        """Return the exact current expression at a local entity index."""
        if type(index) is not int or not 0 <= index < len(self.entities):
            raise ForgeError(
                "INVALID_SKETCH_REFERENCE",
                "Unknown sketch entity index.",
                "model_definition",
            )
        return self.entities[index]

    def entity_geometry(self, index: int) -> Entity2DIR:
        """Calculate one entity without changing its authored expression."""
        entity = self.entity_source(index).entity_geometry()
        if entity is None:
            raise ForgeError(
                "INVALID_SKETCH", "Expected one entity.", "model_definition"
            )
        return entity

    def entity_geometries(self) -> tuple[Entity2DIR, ...]:
        """Calculate entities in their existing owner order."""
        return tuple(self.entity_geometry(i) for i in range(len(self.entities)))

    def operation_source(
        self, operation: SketchOperationIR
    ) -> Shape2DIR | SketchOperationIR:
        """Resolve the source of one exact operation in this sketch."""
        try:
            index = self.operations.index_of(operation)
        except ValueError as error:
            raise ForgeError(
                "INVALID_SKETCH_PATTERN",
                "Expected one exact operation in this Sketch.",
                "model_definition",
            ) from error
        return operation.source.resolve(self.entities, self.patterns, before=index)

    def standard_basis(self) -> Frame:
        """Return the authored standard-plane basis in owner coordinates."""
        if isinstance(self.plane, ConstructionPlaneIR):
            return self.plane.basis()
        if not isinstance(self.plane, Plane):
            raise ForgeError(
                "INVALID_SKETCH", "Expected a standard Plane.", "model_definition"
            )
        basis = standard_frame(self.plane)
        if self.rotation is None:
            return basis
        matrix = rotation_matrix(self.rotation)

        def rotated(vector: XYZ) -> XYZ:
            return (
                sum(a * b for a, b in zip(matrix[0], vector, strict=True)),
                sum(a * b for a, b in zip(matrix[1], vector, strict=True)),
                sum(a * b for a, b in zip(matrix[2], vector, strict=True)),
            )

        return Frame(x=rotated(basis.x), y=rotated(basis.y), z=rotated(basis.z))

    def standard_origin(self) -> ScalarXYZ:
        """Return the owner-local origin without evaluating length expressions."""
        if isinstance(self.plane, ConstructionPlaneIR):
            return self.plane.origin
        if self.origin is not None:
            return self.origin
        x, y, z = self.standard_basis().z
        return (
            scale_scalar(self.offset, x),
            scale_scalar(self.offset, y),
            scale_scalar(self.offset, z),
        )

    def associative_frame(self) -> tuple[ScalarXYZ, Frame]:
        """Resolve the existing standard or associated extrusion sketch frame."""
        from cbpf.ir.shape import Reference

        if isinstance(self.plane, Plane):
            return self.standard_origin(), self.standard_basis()
        if isinstance(self.plane, Reference) and self.plane.is_extrusion_datum:
            return self.plane.extrusion_datum()
        raise ForgeError(
            "UNSUPPORTED_REFERENCE",
            "Expected a standard plane or a supported authored extrusion datum.",
            "model_definition",
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize independently of any solid or extrusion."""
        from cbpf.ir.shape import Face

        plane: str | dict[str, object]
        if isinstance(self.plane, Plane):
            plane = self.plane.value
        elif isinstance(self.plane, ConstructionPlaneIR):
            plane = self.plane.to_dict()
        elif isinstance(self.plane, Face):
            plane = {
                "type": "face",
                "owner": self.plane.owner.to_dict(),
                "selector": self.plane.selector.value,
            }
            if self.plane.local:
                plane["frame"] = "local"
        else:
            plane = {"type": "datum", **self.plane.to_dict()}
        result: dict[str, object] = {
            "type": "sketch",
            "name": self.name,
            "plane": plane,
            "entities": [entity.to_dict() for entity in self.entities],
        }
        if self.offset != 0:
            result["offset"] = dimension_dict(self.offset)
        if self.origin is not None:
            result["origin"] = [dimension_dict(value) for value in self.origin]
        if self.rotation is not None:
            result["rotation"] = list(self.rotation)
        if self.patterns:
            result["patterns"] = [pattern.to_dict() for pattern in self.patterns]
        if self.dimensions is not None:
            result["dimensions"] = self.dimensions.to_dict()
        if self.projections:
            result["projections"] = [item.to_dict() for item in self.projections]
        return result
