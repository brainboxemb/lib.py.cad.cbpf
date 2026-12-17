"""Operation-owned associative datum resolution without concrete dispatch."""

from dataclasses import dataclass

import pytest

from cbpf.ir.coordinates import ScalarXYZ, add_xyz, scale_xyz
from cbpf.ir.operations.history import OperationIR
from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import (
    BodyMoveIR,
    BodyRenameIR,
    BodyRotateIR,
    BooleanIR,
    Reference,
    ShapeIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, Frame


@dataclass(frozen=True)
class IndependentDatumIR(OperationIR):
    """Neutral test producer with no ShapeIR-specific type case."""

    def has_associative_datum(self) -> bool:
        return True

    def associative_datum(
        self, owner: ShapeIR, normal: XYZ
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
    base = ShapeIR(IndependentDatumIR(), position=(2, 3, 4))
    moved = ShapeIR(BodyMoveIR(base, (1, 0, 0)), position=(0, 0, 2))
    named = ShapeIR(BodyRenameIR(moved, "Named"))
    rotated = ShapeIR(BodyRotateIR(named, (90, 0, 0)))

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
    box = ShapeIR(BoxIR(10, 10, 20))
    other = ShapeIR(IndependentDatumIR())
    assert not Reference(box, "top").is_extrusion_datum
    joined = ShapeIR(BooleanIR(box, other, "join"))
    assert Reference(joined, "top").is_extrusion_datum
    origin, _ = Reference(joined, "top").extrusion_datum()
    assert tuple(scalar_value(value) for value in origin) == (0, 0, 10)

    cut = ShapeIR(BooleanIR(box, other, "cut"))
    assert not Reference(cut, "top").is_extrusion_datum
    with pytest.raises(ForgeError, match="Expected a finite extrusion"):
        Reference(cut, "top").extrusion_datum()
