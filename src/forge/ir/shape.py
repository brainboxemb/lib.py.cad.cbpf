"""Immutable common geometry and placement contract."""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Literal

from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.cylinder import CylinderIR
from forge.ir.sphere import SphereIR


@dataclass(frozen=True)
class ShapeIR:
    """One primitive or composite geometry with local XYZ position."""

    geometry: BoxIR | CylinderIR | SphereIR | BooleanIR
    position: tuple[float, float, float] = (0, 0, 0)

    def __post_init__(self) -> None:
        """Validate geometry and normalize placement."""
        if not isinstance(self.geometry, (BoxIR, CylinderIR, SphereIR, BooleanIR)):
            raise ForgeError(
                "INVALID_GEOMETRY", "Expected typed geometry.", "model_definition"
            )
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
        px, py, pz = self.position
        return replace(
            self,
            position=(
                px + _coordinate(x, "x"),
                py + _coordinate(y, "y"),
                pz + _coordinate(z, "z"),
            ),
        )

    def to_dict(self) -> dict[str, object]:
        """Return inspectable geometry and local placement."""
        return {"geometry": self.geometry.to_dict(), "position": list(self.position)}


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
