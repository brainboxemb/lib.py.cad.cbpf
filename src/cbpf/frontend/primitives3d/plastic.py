"""Production-compatible target-dependent plastic features."""

from __future__ import annotations

from dataclasses import dataclass, field

from cbpf.frontend.authoring import require_owned, track_owned
from cbpf.frontend.operations import Application
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.coordinates import coordinate
from cbpf.ir.operations.history import Relation
from cbpf.ir.primitives3d.plastic import (
    BossIR,
    LipIR,
    PlasticIR,
    PlasticSpec,
    RestIR,
    SnapFitIR,
)
from cbpf.ir.shape import Face, Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ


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
        placed = PlacedPlasticFeature(
            self.feature, (coordinate(x, "x"), coordinate(y, "y"), coordinate(z, "z"))
        )
        track_owned(placed._identity)
        return placed

    def on(self, target: Face, *, x: float = 0, y: float = 0) -> PlacedPlasticFeature:
        """Place a Boss on the exact shell inner bottom in owner XY coordinates."""
        if not isinstance(target, Face):
            raise ForgeError(
                "INVALID_PLASTIC_FEATURE",
                "Expected an explicit Face.",
                "model_definition",
            )
        placed = PlacedPlasticFeature(
            self.feature, (coordinate(x, "x"), coordinate(y, "y"), 0), target
        )
        track_owned(placed._identity, support=target.owner)
        return placed

    def _accepts_relation(self, relation: Relation) -> bool:
        if relation is Relation.JOIN:
            raise ForgeError(
                "INVALID_PLASTIC_FEATURE",
                "Place the feature first.",
                "model_definition",
            )
        return False

    def _apply_to(self, receiver: Shape3DIR, relation: Relation) -> Application:
        raise ForgeError(
            "INVALID_PLASTIC_FEATURE", "Place the feature first.", "model_definition"
        )

    def _source_key(self) -> object:
        raise ForgeError(
            "INVALID_FEATURE", "Place the feature first.", "model_definition"
        )


@dataclass(frozen=True)
class PlacedPlasticFeature:
    """Apply a placed feature to its receiver with +."""

    feature: PlasticSpec
    position: XYZ
    face: Face | None = None
    _identity: object = field(default_factory=object, compare=False, repr=False)

    def to_ir(self, source: Shape3DIR) -> PlasticIR:
        """Retain the exact source body and native feature intent."""
        return PlasticIR(source, self.feature, self.position, self.face, self._identity)

    def _accepts_relation(self, relation: Relation) -> bool:
        return relation is Relation.JOIN

    def _source_key(self) -> object:
        return self._identity

    def _apply_to(self, receiver: Shape3DIR, relation: Relation) -> Application:
        assert relation is Relation.JOIN
        require_owned(self._identity)
        if self.face is not None:
            require_owned(self.face.owner)
        return Application((Shape3DIR(self.to_ir(receiver), name=receiver.name),))
