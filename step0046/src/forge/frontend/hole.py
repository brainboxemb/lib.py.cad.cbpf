"""Target-dependent native drilling intent, independent of any backend."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from forge.frontend.parameters import Scalar, dimension_value
from forge.ir.dimensions import positive_scalar_dimension
from forge.ir.shape import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    Face,
    HoleIR,
    HoleThreadIR,
    Reference,
    ScalarValue,
    ScalarXYZ,
    ShapeIR,
)
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis, Faces, Vector
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True, init=False)
class Hole:
    """Describe a drilled hole without creating an independent solid."""

    diameter: ScalarValue | None
    depth: ScalarValue | Depth
    direction: XYZ | None
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None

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
        _initialize(self, d, depth, direction, None)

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

    def on(
        self, target: Face | Reference, *, x: Scalar = 0, y: Scalar = 0
    ) -> PlacedHole:
        """Place one hole in an exact receiver's attached face sketch.

        Args:
            target: Actual planar face or unambiguous cardinal datum.
            x: Face-local X offset in mm.
            y: Face-local Y offset in mm.

        Returns:
            A placed operation bound to the receiver snapshot.
        """
        if isinstance(target, Reference):
            try:
                selector = Faces(target.name)
            except ValueError as error:
                raise ForgeError(
                    "INVALID_HOLE",
                    "Expected a cardinal face datum.",
                    "model_definition",
                ) from error
            normal = target.owner.orientation_frame().vector(
                {
                    Faces.TOP: (0, 0, 1),
                    Faces.BOTTOM: (0, 0, -1),
                    Faces.LEFT: (-1, 0, 0),
                    Faces.RIGHT: (1, 0, 0),
                    Faces.FRONT: (0, -1, 0),
                    Faces.BACK: (0, 1, 0),
                }[selector]
            )
            directions: dict[tuple[float, ...], Faces] = {
                (0, 0, 1): Faces.TOP,
                (0, 0, -1): Faces.BOTTOM,
                (-1, 0, 0): Faces.LEFT,
                (1, 0, 0): Faces.RIGHT,
                (0, -1, 0): Faces.FRONT,
                (0, 1, 0): Faces.BACK,
            }
            cardinal = tuple(round(v, 9) for v in normal)
            if cardinal not in directions:
                raise ForgeError(
                    "INVALID_HOLE",
                    "Expected a cardinal face normal.",
                    "model_definition",
                )
            target = Face(target.owner, directions[cardinal])
        if not isinstance(target, Face):
            raise ForgeError(
                "INVALID_HOLE", "Expected a planar face.", "model_definition"
            )
        return PlacedHole(
            self,
            (dimension_value(x), dimension_value(y), 0),
            self.direction,
            target,
        )


@dataclass(frozen=True, init=False)
class CounterboreHole(Hole):
    """Describe a drilled hole with a larger cylindrical head recess."""

    def __init__(
        self,
        *,
        d: Scalar,
        counterbore_d: Scalar,
        counterbore_depth: Scalar,
        depth: Scalar | Depth = Depth.THROUGH_ALL,
        direction: Axis | Vector | None = None,
    ) -> None:
        """Create a counterbored hole with independent drill and recess depths."""
        _initialize(
            self,
            d,
            depth,
            direction,
            CounterboreIR(
                dimension_value(counterbore_d), dimension_value(counterbore_depth)
            ),
        )


@dataclass(frozen=True, init=False)
class CountersinkHole(Hole):
    """Describe a drilled hole with a conical head recess."""

    def __init__(
        self,
        *,
        d: Scalar,
        countersink_d: Scalar,
        countersink_angle: Scalar = 90,
        depth: Scalar | Depth = Depth.THROUGH_ALL,
        direction: Axis | Vector | None = None,
    ) -> None:
        """Create a countersunk hole; the angle is included degrees."""
        _initialize(
            self,
            d,
            depth,
            direction,
            CountersinkIR(
                dimension_value(countersink_d), dimension_value(countersink_angle)
            ),
        )


@dataclass(frozen=True, init=False)
class ThreadedHole(Hole):
    """Describe a tapped hole using a native thread designation."""

    def __init__(
        self,
        *,
        thread: str,
        d: Scalar | None = None,
        depth: Scalar | Depth = Depth.THROUGH_ALL,
        direction: Axis | Vector | None = None,
        hand: Literal["right", "left"] = "right",
        thread_depth: Scalar | None = None,
        modeled: bool = False,
        ease_out: Scalar | Literal["standard", "short"] | None = None,
    ) -> None:
        """Use the standard drill diameter unless an explicit d is supplied."""
        _initialize(
            self,
            d,
            depth,
            direction,
            HoleThreadIR(
                thread,
                hand,
                None if thread_depth is None else dimension_value(thread_depth),
                modeled,
                ease_out
                if isinstance(ease_out, str) or ease_out is None
                else dimension_value(ease_out),
            ),
        )


@dataclass(frozen=True)
class PlacedHole:
    """A hole entry, still independent of any receiver until subtraction."""

    hole: Hole
    entry: ScalarXYZ
    direction: XYZ | None
    face: Face | None = None

    def to_ir(self, source: ShapeIR) -> HoleIR:
        """Bind the operation to the exact authored receiver."""
        return HoleIR(
            source,
            self.hole.diameter,
            self.hole.depth,
            self.entry,
            self.direction,
            self.hole.options,
            self.face,
        )


def _initialize(
    hole: Hole,
    d: Scalar | None,
    depth: Scalar | Depth,
    direction: Axis | Vector | None,
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None,
) -> None:
    if d is None and not isinstance(options, HoleThreadIR):
        raise ForgeError(
            "INVALID_HOLE", "Expected a drill diameter.", "model_definition"
        )
    object.__setattr__(
        hole,
        "diameter",
        None if d is None else positive_scalar_dimension(dimension_value(d), "d"),
    )
    object.__setattr__(
        hole,
        "depth",
        depth
        if isinstance(depth, Depth)
        else positive_scalar_dimension(dimension_value(depth), "depth"),
    )
    if direction is not None and not isinstance(direction, (Axis, Vector)):
        raise ForgeError("INVALID_HOLE", "Expected Axis or Vector.", "model_definition")
    object.__setattr__(
        hole, "direction", None if direction is None else direction.unit_vector()
    )
    object.__setattr__(hole, "options", options)
