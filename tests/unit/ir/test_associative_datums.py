"""Operation-owned associative datum resolution without concrete dispatch."""

from dataclasses import dataclass

import pytest

from cbpf.ir.coordinates import ScalarXYZ, add_xyz, scale_xyz
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import Shape3DOperationIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.shape import (
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    Reference,
    Shape3DIR,
)
from cbpf.ir.sketch import Rectangle2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, Frame


@dataclass(frozen=True)
class IndependentDatumIR(Shape3DOperationIR):
    """Neutral test producer with no Shape3DIR-specific type case."""

    def has_associative_datum(self) -> bool:
        return True

    def associative_datum(
        self, owner: Shape3DIR, normal: XYZ
    ) -> tuple[ScalarXYZ, Frame]:
        point = add_xyz(owner.position, scale_xyz(4, normal))
        return point, Frame().cardinal(normal)

    def to_dict(self) -> dict[str, object]:
        return {"type": "independent_datum"}


def test_associative_datum_follows_original_rigid_operation_objects():
    """Given: A neutral producer and original Move, Rename and Rotate objects.
    When: Resolve the exact owner's authored top datum at each step.
    Then: Preserve the point, basis and original operation history without type cases.
    """
    base = Shape3DIR(IndependentDatumIR(), position=(2, 3, 4))
    moved = Shape3DIR(BodyMoveIR(base, (1, 0, 0)), position=(0, 0, 2))
    named = Shape3DIR(BodyRenameIR(moved, "Named"))
    rotated = Shape3DIR(BodyRotateIR(named, (90, 0, 0)))

    for shape, expected in (
        (base, (2, 3, 8)),
        (moved, (3, 3, 10)),
        (named, (3, 3, 10)),
        (rotated, (3, -1, 6)),
    ):
        reference = Reference(shape, "top")
        assert reference.is_extrusion_datum
        origin, basis = reference.extrusion_datum()
        assert tuple(scalar_value(value) for value in origin) == pytest.approx(expected)
        assert reference.frame().point == pytest.approx(expected)
        assert basis.z == pytest.approx((0, -1, 0) if shape is rotated else (0, 0, 1))
    assert rotated.operations[-1] is rotated.geometry
    assert rotated.operations[0] is base.geometry


def test_join_participant_support_is_distinct_from_datum_initiation():
    """Given: A box and a neutral operation with an associative datum.
    When: Inspect the box, their join, and the corresponding cut.
    Then: Preserve box participation and the existing join-only eligibility.
    """
    box = Shape3DIR(BoxIR(10, 10, 20))
    other = Shape3DIR(IndependentDatumIR())
    assert not Reference(box, "top").is_extrusion_datum
    joined = Shape3DIR(BooleanIR(box, other, "join"))
    assert Reference(joined, "top").is_extrusion_datum
    origin, _ = Reference(joined, "top").extrusion_datum()
    assert tuple(scalar_value(value) for value in origin) == (0, 0, 10)

    cut = Shape3DIR(BooleanIR(box, other, "cut"))
    assert not Reference(cut, "top").is_extrusion_datum
    with pytest.raises(ForgeError, match="Expected a finite extrusion"):
        Reference(cut, "top").extrusion_datum()


def test_rigid_datum_history_retains_reference_coordinates():
    """Given: An extrusion, translated, renamed and then rotated around X.
    When: Resolve the authored top reference through all three operations.
    Then: Preserve the transformed point and normal independently of labels.
    """
    stock = Shape3DIR(ExtrudeIR(Rectangle2DIR(10, 6), 8))
    moved = stock.translated(3, 4, 5)
    named = Shape3DIR(BodyRenameIR(moved, "Raised"))
    rotated = Shape3DIR(BodyRotateIR(named, (90, 0, 0)))
    for owner in (stock, moved, named, rotated):
        assert Reference(owner, "top").is_extrusion_datum
    origin, basis = Reference(rotated, "top").extrusion_datum()
    assert tuple(scalar_value(value) for value in origin) == pytest.approx((3, -4, 5))
    assert basis.z == pytest.approx((0, -1, 0))
    cut = Shape3DIR(BooleanIR(stock, stock.translated(2, 0, 0), "cut"))
    assert not Reference(cut, "top").is_extrusion_datum


def test_rigid_datum_history_retains_resolution_boundaries():
    """Given: An eligible extrusion history with unresolved orientation.
    When: Resolve its datum or join incompatible authored normals.
    Then: Retain the distinct eligibility and actual resolution checks.
    """
    stock = Shape3DIR(ExtrudeIR(Rectangle2DIR(10, 6), 8))
    angle = ParameterIR("angle_deg", LiteralIR(90), "deg")
    symbolic = Shape3DIR(BodyRotateIR(stock, (angle, 0, 0)))
    assert Reference(symbolic, "top").is_extrusion_datum
    with pytest.raises(ForgeError, match="Symbolic angular datum orientation"):
        Reference(symbolic, "top").extrusion_datum()
    rotated = Shape3DIR(BodyRotateIR(stock, (90, 0, 0)))
    join = Shape3DIR(BooleanIR(stock, rotated, "join"))
    assert Reference(join, "top").is_extrusion_datum
    with pytest.raises(ForgeError, match="matching support normals"):
        Reference(join, "top").extrusion_datum()
