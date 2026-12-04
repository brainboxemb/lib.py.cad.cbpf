"""Immutable sketch ownership and compatibility exports for profile intent."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from forge.ir.coordinates import ScalarValue, scalar_coordinates
from forge.ir.dimensions import dimension_dict
from forge.ir.operations.profile import Boolean2DIR, ProfileMoveIR
from forge.ir.primitives2d.circle import Circle2DIR
from forge.ir.primitives2d.contour import (
    ArcThroughSegmentIR,
    ContourIR,
    ContourVertexIR,
    LineSegmentIR,
)
from forge.ir.primitives2d.ellipse import Ellipse2DIR
from forge.ir.primitives2d.profile import ProfileIR
from forge.ir.primitives2d.rectangle import Rectangle2DIR
from forge.ir.primitives2d.regular_polygon import RegularPolygon2DIR
from forge.ir.primitives2d.rounded_rectangle import RoundedRectangle2DIR
from forge.ir.primitives2d.slot import CurvedSlot2DIR, StraightSlot2DIR
from forge.ir.primitives2d.text import Text2DIR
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

__all__ = [
    "ArcThroughSegmentIR",
    "Boolean2DIR",
    "Circle2DIR",
    "ContourIR",
    "ContourVertexIR",
    "CurvedSlot2DIR",
    "Ellipse2DIR",
    "LineSegmentIR",
    "ProfileIR",
    "ProfileMoveIR",
    "Rectangle2DIR",
    "RegularPolygon2DIR",
    "RoundedRectangle2DIR",
    "SketchEntityIR",
    "SketchIR",
    "StraightSlot2DIR",
    "Text2DIR",
]


SketchEntityIR = (
    Rectangle2DIR
    | Circle2DIR
    | ContourIR
    | RoundedRectangle2DIR
    | Ellipse2DIR
    | RegularPolygon2DIR
    | StraightSlot2DIR
    | CurvedSlot2DIR
    | Text2DIR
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
    offset: ScalarValue = 0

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
        offset = scalar_coordinates(self.offset, 0, 0)[0]
        if offset != 0 and not isinstance(self.plane, Plane):
            raise ForgeError(
                "INVALID_SKETCH",
                "Offset requires a standard Plane.",
                "model_definition",
            )
        object.__setattr__(self, "offset", offset)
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
        if self.patterns:
            result["patterns"] = [pattern.to_dict() for pattern in self.patterns]
        return result
