"""Production-compatible target-dependent plastic features."""

from __future__ import annotations

from dataclasses import dataclass

from forge.frontend.parameters import Scalar, dimension_value
from forge.ir.coordinates import coordinate
from forge.ir.primitives3d.plastic import (
    BossIR,
    LipIR,
    PlasticIR,
    PlasticSpec,
    RestIR,
    SnapFitIR,
)
from forge.ir.shape import Face, ShapeIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ


def Boss(
    *,
    d: Scalar,
    h: Scalar,
    hole_d: Scalar | None = None,
    direction: XYZ | None = None,
) -> PlasticFeature:
    """Create a screw boss to be placed on a receiving surface."""
    return PlasticFeature(
        BossIR(
            dimension_value(d),
            dimension_value(h),
            None if hole_d is None else dimension_value(hole_d),
            direction,
        )
    )


def Lip(*, width: Scalar, height: Scalar) -> PlasticFeature:
    """Create a lip to be placed on an actual shell rim."""
    return PlasticFeature(LipIR(dimension_value(width), dimension_value(height)))


def Rest(
    *,
    width: Scalar,
    height: Scalar,
    length: Scalar | None = None,
    along: XYZ | None = None,
    direction: XYZ | None = None,
) -> PlasticFeature:
    """Create a round or elongated support pad."""
    return PlasticFeature(
        RestIR(
            dimension_value(width),
            dimension_value(height),
            None if length is None else dimension_value(length),
            along,
            direction,
        )
    )


def SnapFit(
    *,
    length: Scalar,
    thickness: Scalar,
    width: Scalar,
    catch_depth: Scalar,
    catch_length: Scalar,
    hook: XYZ,
    direction: XYZ | None = None,
) -> PlasticFeature:
    """Create a cantilever snap fit with a directed hook."""
    return PlasticFeature(
        SnapFitIR(
            dimension_value(length),
            dimension_value(thickness),
            dimension_value(width),
            dimension_value(catch_depth),
            dimension_value(catch_length),
            hook,
            direction,
        )
    )


@dataclass(frozen=True)
class PlasticFeature:
    """An unapplied plastic feature, not an independent solid."""

    feature: PlasticSpec

    def at(self, x: float, y: float, z: float) -> PlacedPlasticFeature:
        """Place at a literal XYZ point on the receiver in its owner frame."""
        return PlacedPlasticFeature(
            self.feature, (coordinate(x, "x"), coordinate(y, "y"), coordinate(z, "z"))
        )

    def on(self, target: Face, *, x: float = 0, y: float = 0) -> PlacedPlasticFeature:
        """Place a Boss on the exact shell inner bottom in owner XY coordinates."""
        if not isinstance(target, Face):
            raise ForgeError(
                "INVALID_PLASTIC_FEATURE",
                "Expected an explicit Face.",
                "model_definition",
            )
        return PlacedPlasticFeature(
            self.feature, (coordinate(x, "x"), coordinate(y, "y"), 0), target
        )


@dataclass(frozen=True)
class PlacedPlasticFeature:
    """Apply a placed feature to its receiver with +."""

    feature: PlasticSpec
    position: XYZ
    face: Face | None = None

    def to_ir(self, source: ShapeIR) -> PlasticIR:
        """Retain the exact source body and native feature intent."""
        return PlasticIR(source, self.feature, self.position, self.face)
