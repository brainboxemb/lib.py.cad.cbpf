"""Immutable common geometry and placement contract."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Literal

from forge.diagnostics import ForgeError
from forge.geometry import Anchor, Axis
from forge.ir.box import BoxIR
from forge.ir.cylinder import CylinderIR
from forge.ir.sphere import SphereIR


@dataclass(frozen=True)
class ShapeIR:
    """One primitive or composite geometry with local XYZ position."""

    geometry: BoxIR | CylinderIR | SphereIR | BooleanIR | BodyMoveIR
    position: tuple[float, float, float] = (0, 0, 0)
    anchor: Anchor | str = Anchor.CENTER

    def __post_init__(self) -> None:
        """Validate geometry and normalize placement."""
        if not isinstance(
            self.geometry, (BoxIR, CylinderIR, SphereIR, BooleanIR, BodyMoveIR)
        ):
            raise ForgeError(
                "INVALID_GEOMETRY", "Expected typed geometry.", "model_definition"
            )
        anchor = _anchor(self.anchor)
        if (
            isinstance(self.geometry, (BooleanIR, BodyMoveIR))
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

    def translated(self, x: float, y: float, z: float) -> ShapeIR:
        """Return the same geometry at a relative displacement."""
        offset = (_coordinate(x, "x"), _coordinate(y, "y"), _coordinate(z, "z"))
        if isinstance(self.geometry, (BooleanIR, BodyMoveIR)):
            if offset == (0, 0, 0):
                return self
            return ShapeIR(BodyMoveIR(self, offset))
        px, py, pz = self.position
        return replace(
            self,
            position=(
                px + offset[0],
                py + offset[1],
                pz + offset[2],
            ),
        )

    def positioned(
        self, x: float, y: float, z: float, anchor: Anchor | str | None = None
    ) -> ShapeIR:
        """Place the selected datum absolutely, retaining the constructor datum."""
        point = (_coordinate(x, "x"), _coordinate(y, "y"), _coordinate(z, "z"))
        if isinstance(self.geometry, (BooleanIR, BodyMoveIR)):
            if anchor is not None:
                raise ForgeError(
                    "UNSUPPORTED_PLACEMENT",
                    "Explicit composite anchors are deferred.",
                    "model_definition",
                )
            ox, oy, oz = self.origin_position()
            return self.translated(point[0] - ox, point[1] - oy, point[2] - oz)
        selected = self.anchor if anchor is None else _anchor(anchor)
        if selected is self.anchor:
            return replace(self, position=point)
        own = _anchor_offset(self.geometry, _anchor(self.anchor))
        chosen = _anchor_offset(self.geometry, _anchor(selected))
        return replace(
            self,
            position=(
                point[0] + own[0] - chosen[0],
                point[1] + own[1] - chosen[1],
                point[2] + own[2] - chosen[2],
            ),
        )

    def origin_position(self) -> tuple[float, float, float]:
        """Resolve the authored local origin, independent of native identity."""
        x, y, z = self.position
        geometry = self.geometry
        if isinstance(geometry, BooleanIR):
            ox, oy, oz = geometry.left.origin_position()
            return (x + ox, y + oy, z + oz)
        if isinstance(geometry, BodyMoveIR):
            ox, oy, oz = geometry.source.origin_position()
            dx, dy, dz = geometry.offset
            return (x + ox + dx, y + oy + dy, z + oz + dz)
        return self.position

    def center_position(self) -> tuple[float, float, float]:
        """Resolve the centered geometry position without backend knowledge."""
        if (
            isinstance(self.geometry, (BooleanIR, BodyMoveIR))
            or self.anchor is Anchor.CENTER
        ):
            return self.position
        x, y, z = self.position
        dx, dy, dz = _anchor_offset(self.geometry, _anchor(self.anchor))
        return (x - dx, y - dy, z - dz)

    def to_dict(self) -> dict[str, object]:
        """Return inspectable geometry, datum and local placement."""
        result: dict[str, object] = {
            "geometry": self.geometry.to_dict(),
            "position": list(self.position),
        }
        if self.anchor is not Anchor.CENTER:
            result["anchor"] = _anchor(self.anchor).value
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
    offset: tuple[float, float, float]

    def __post_init__(self) -> None:
        """Validate one composite source and nonzero finite displacement."""
        if not isinstance(self.source, ShapeIR) or not isinstance(
            self.source.geometry, (BooleanIR, BodyMoveIR)
        ):
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected a composite body.", "model_definition"
            )
        if not isinstance(self.offset, tuple) or len(self.offset) != 3:
            raise ForgeError(
                "INVALID_TRANSLATION", "Expected XYZ offset.", "model_definition"
            )
        x, y, z = self.offset
        offset = (_coordinate(x, "x"), _coordinate(y, "y"), _coordinate(z, "z"))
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
            "offset": list(self.offset),
        }


def _anchor(value: Anchor | str) -> Anchor:
    try:
        return Anchor(value)
    except (TypeError, ValueError) as error:
        raise ForgeError(
            "INVALID_ANCHOR", "Expected a named bounds anchor.", "model_definition"
        ) from error


def _anchor_offset(
    geometry: BoxIR | CylinderIR | SphereIR, anchor: Anchor
) -> tuple[float, float, float]:
    if isinstance(geometry, BoxIR):
        extents = (geometry.length / 2, geometry.width / 2, geometry.height / 2)
    elif isinstance(geometry, SphereIR):
        extents = (geometry.radius, geometry.radius, geometry.radius)
    else:
        axis = geometry.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        ux, uy, uz = axis.unit_vector()
        radius = geometry.diameter / 2
        half = geometry.height / 2
        extents = (
            half * abs(ux) + radius * math.hypot(uy, uz),
            half * abs(uy) + radius * math.hypot(ux, uz),
            half * abs(uz) + radius * math.hypot(ux, uy),
        )
    sx, sy, sz = anchor.vector
    return (sx * extents[0], sy * extents[1], sz * extents[2])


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
