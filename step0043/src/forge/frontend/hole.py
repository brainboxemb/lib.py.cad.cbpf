"""Target-dependent native drilling intent, independent of any backend."""

from __future__ import annotations

from dataclasses import dataclass

from forge.frontend.parameters import Scalar, dimension_value
from forge.ir.dimensions import positive_scalar_dimension
from forge.ir.shape import Depth, HoleIR, ScalarValue, ScalarXYZ, ShapeIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis, Vector
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True, init=False)
class Hole:
    """Describe a drilled hole without creating an independent solid."""

    diameter: ScalarValue
    depth: ScalarValue | Depth
    direction: XYZ | None

    def __init__(
        self,
        *,
        d: Scalar,
        depth: Scalar | Depth = Depth.THROUGH_ALL,
        direction: Axis | Vector | None = None,
    ) -> None:
        """Create a through-all or blind hole.

        Args:
            d: Positive diameter in mm.
            depth: Positive drill depth in mm, or Depth.THROUGH_ALL.
            direction: Inward direction, required for absolute entry placement.
        """
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(dimension_value(d), "d")
        )
        object.__setattr__(
            self,
            "depth",
            depth
            if isinstance(depth, Depth)
            else positive_scalar_dimension(dimension_value(depth), "depth"),
        )
        if direction is not None and not isinstance(direction, (Axis, Vector)):
            raise ForgeError(
                "INVALID_HOLE", "Expected Axis or Vector.", "model_definition"
            )
        object.__setattr__(
            self, "direction", None if direction is None else direction.unit_vector()
        )

    def at(self, x: Scalar, y: Scalar, z: Scalar) -> PlacedHole:
        """Set the actual entry point in owner coordinates.

        Args:
            x: Entry X in mm.
            y: Entry Y in mm.
            z: Entry Z in mm.

        Returns:
            A placed operation that can be subtracted from a receiver.
        """
        if self.direction is None:
            raise ForgeError(
                "INVALID_HOLE",
                "Absolute placement requires an explicit direction.",
                "model_definition",
            )
        return PlacedHole(
            self,
            (dimension_value(x), dimension_value(y), dimension_value(z)),
            self.direction,
        )


@dataclass(frozen=True)
class PlacedHole:
    """A hole entry, still independent of any receiver until subtraction."""

    hole: Hole
    entry: ScalarXYZ
    direction: XYZ

    def to_ir(self, source: ShapeIR) -> HoleIR:
        """Bind the operation to the exact authored receiver."""
        return HoleIR(
            source, self.hole.diameter, self.hole.depth, self.entry, self.direction
        )
