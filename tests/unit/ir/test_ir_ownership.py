"""Neutral IR owns support dimensions and authored origins without frontend."""

from dataclasses import dataclass

import pytest

from cbpf.ir import (
    BooleanIR,
    BoxIR,
    ComponentIR,
    ConeIR,
    CylinderIR,
    ModelIR,
    Move3DIR,
    Position3DIR,
    Shape3DIR,
    SphereIR,
    TorusIR,
)
from cbpf.ir.operations.history import (
    Lineage,
    MaterialUse,
    Relation,
    RestrictedMaterial,
    Shape3DOperationIR,
)
from cbpf.ir.operations.origin import DatumPreservingOperationIR, SourceOperationIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.profile import Shape2DIR
from cbpf.ir.primitives2d.slot import StraightSlot2DIR
from cbpf.ir.primitives3d import PrimitiveGeometryIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.shape import JointCutIR, Reference, ScaleIR, SplitIR
from cbpf.ir.sketch import Circle2DIR as LegacyCircle2DIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Keep, Plane


@pytest.mark.parametrize(
    ("primitive", "extent"),
    [
        (BoxIR(10, 20, 30), (5, 10, 15)),
        (CylinderIR(10, 20, Axis.X), (10, 5, 5)),
        (ConeIR(10, 20), (5, 5, 10)),
        (SphereIR(5), (5, 5, 5)),
        (TorusIR(10, 2), (12, 12, 2)),
    ],
    ids=["box", "cylinder-x", "cone", "sphere", "torus"],
)
def test_primitive_owns_neutral_support(primitive, extent):
    """Check that the neutral primitive, not public authoring, owns its bounds.

    Given: Five typed primitive geometries and independent half extents.
    When: Their support, bottom anchor and shape orientation are queried.
    Then: Extents and anchor match the geometric values, with matching frames.
    """
    shape = Shape3DIR(primitive)

    assert isinstance(primitive, PrimitiveGeometryIR)
    assert primitive.half_extents() == pytest.approx(extent)
    assert primitive.anchor_offset(Anchor.BOTTOM) == pytest.approx((0, 0, -extent[2]))
    assert shape.orientation_frame() == primitive.orientation_frame()


def test_symbolic_support_retains_authored_parameter():
    """Keep the parameter expression in the neutral support coordinates.

    Given: A box whose height is a named 30 mm parameter.
    When: The top anchor offset is evaluated.
    Then: Z is 15 mm and its IR is still symbolic, not a frozen literal.
    """
    height = ParameterIR("height_mm", LiteralIR(30), "mm")
    primitive = BoxIR(10, 20, height)

    z = primitive.anchor_offset(Anchor.TOP)[2]

    assert scalar_value(z) == 15
    assert z.to_dict()["type"] != "literal"


def test_boolean_and_source_operations_own_authored_origins():
    """Retain the first operand's origin and relative symbolic displacement.

    Given: Two explicitly positioned box intents and a named X offset of 7 mm.
    When: The IR represents their union and then the relative move.
    Then: The union origin is (3, 4, 5); the moved origin is (10, 4, 5),
          with its X coordinate still symbolic.
    """
    left = Shape3DIR(BoxIR(20, 20, 10), position=(3, 4, 5))
    right = Shape3DIR(BoxIR(8, 8, 8), position=(2, 1, 0))
    joined = Shape3DIR(BooleanIR(left, right))
    offset = ParameterIR("offset_mm", LiteralIR(7), "mm")
    moved = Shape3DIR(Move3DIR(joined, (offset, 0, 0)))

    assert left.producer.origin_coordinates() is None
    assert left.origin_coordinates() == (3, 4, 5)
    assert joined.producer.origin_coordinates() == (3, 4, 5)
    assert isinstance(moved.producer, DatumPreservingOperationIR)
    xyz = moved.producer.origin_coordinates()
    assert xyz is not None
    assert tuple(scalar_value(v) for v in xyz) == (10, 4, 5)
    assert xyz[0].to_dict()["type"] != "literal"
    assert moved.origin_coordinates() == xyz


def test_invalid_boolean_ir_operands_and_operator():
    """Given: A neutral Box and invalid operand or operation name.
    When: Construct the Boolean IR directly.
    Then: Reject both invalid definitions at the IR boundary.
    """
    box = Shape3DIR(BoxIR(1, 2, 3))
    with pytest.raises(ForgeError, match="two Shape3DIR"):
        BooleanIR(box, 1)
    with pytest.raises(ForgeError, match="join, cut or intersect"):
        BooleanIR(box, box, "invalid")


def test_profile_owners_preserve_identity_and_serialization():
    """Given: Circle and straight-slot profile IR.
    When: Inspect the profile type and serialize their owning sketch.
    Then: Preserve the shared profile contract, identity and entity payloads.
    """
    circle = Circle2DIR(8)
    slot = StraightSlot2DIR("center_point", (0, 0), (10, 0), 8)
    assert Circle2DIR is LegacyCircle2DIR
    assert isinstance(circle, Shape2DIR)
    assert isinstance(slot, Shape2DIR)
    sketch = SketchIR("profiles", Plane.XY, (circle, slot))
    assert sketch.to_dict()["entities"] == [circle.to_dict(), slot.to_dict()]
    with pytest.raises(TypeError):
        Shape2DIR()


@pytest.mark.parametrize(
    ("family", "code"),
    [
        ("joint", "INVALID_BOOLEAN"),
        ("complete_split", "INVALID_SPLIT"),
        ("retained_split", "INVALID_SPLIT"),
        ("scale", "INVALID_SCALE"),
    ],
)
def test_exclusive_material_ownership_by_exact_identity(family, code):
    """Given: Restricted material results and equal independent stock.
    When: Validate roots with independent or shared stock in local owners.
    Then: Admit equal independent objects but reject exact dependency reuse.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    independent = Shape3DIR(BoxIR(20, 8, 6))
    assert stock == independent and stock is not independent
    if family == "joint":
        geometry = JointCutIR(
            (stock, Shape3DIR(BoxIR(5, 5, 5))), Shape3DIR(BoxIR(2, 2, 2))
        )
    elif family == "scale":
        geometry = ScaleIR(stock, 2)
    else:
        keep = Keep.BOTH if family == "complete_split" else Keep.POSITIVE
        geometry = SplitIR(stock, Plane.YZ, keep)
    result = Shape3DIR(geometry)
    model = ModelIR((result, independent))
    assert model.objects[0] is result and model.objects[1] is independent
    for roots in (
        (result, stock),
        (ComponentIR("First", (result,)), ComponentIR("Second", (stock,))),
    ):
        with pytest.raises(ForgeError, match="exclusive material dependencies") as err:
            ModelIR(roots)
        assert err.value.code == code


@pytest.mark.parametrize(
    ("restriction", "datum_code"),
    [
        (RestrictedMaterial.JOINT, "UNSUPPORTED_REFERENCE"),
        (RestrictedMaterial.COMPLETE_SPLIT, "INVALID_SPLIT"),
        (RestrictedMaterial.RETAINED_SPLIT, "INVALID_SPLIT"),
    ],
)
def test_result_datum_admission_uses_declared_restriction(restriction, datum_code):
    """Given: A neutral operation declaring a non-scalar datum result.
    When: Resolve datums or use the result as a new Scale or Split source.
    Then: Apply the declared restriction, not a concrete producer type.
    """

    @dataclass(frozen=True)
    class IndependentRestrictedIR(Shape3DOperationIR):
        kind: RestrictedMaterial

        def material_restriction(self):
            return self.kind

        def to_dict(self):
            return {"type": "independent", "restriction": self.kind.value}

    shape = Shape3DIR(IndependentRestrictedIR(restriction))
    for datum in (
        shape.origin_coordinates,
        shape.center_position,
        shape.orientation_frame,
        lambda: Reference(shape, "origin"),
    ):
        with pytest.raises(ForgeError) as err:
            datum()
        assert err.value.code == datum_code
    with pytest.raises(ForgeError) as err:
        SplitIR(shape, Plane.YZ)
    assert err.value.code == "INVALID_SPLIT"
    with pytest.raises(ForgeError) as err:
        ScaleIR(shape, 2)
    assert err.value.code == "INVALID_SCALE"
    if restriction is not RestrictedMaterial.JOINT:
        with pytest.raises(ForgeError) as err:
            shape.rotated(0, 0, 10)
        assert err.value.code == "INVALID_SPLIT"


def test_absolute_primitive_placement_uses_declared_move_lineage():
    """Given: A primitive and an independent neutral Move implementation.
    When: Position the moved primitive using its top rather than bottom anchor.
    Then: Preserve the original primitive datum and exact moved receiver.
    """

    @dataclass(frozen=True)
    class IndependentMoveIR(SourceOperationIR):
        source: Shape3DIR

        def lineage(self):
            return Lineage(
                self.source, relation=Relation.TRANSFORM, use=MaterialUse.MOVE
            )

        def origin_coordinates(self):
            x, y, z = self.source.origin_coordinates()
            return (x + 4, y, z)

        def to_dict(self):
            return {"type": "independent_move", "source": self.source.to_dict()}

    stock = Shape3DIR(BoxIR(20, 8, 6), position=(1, 2, 3), anchor=Anchor.BOTTOM)
    moved = Shape3DIR(IndependentMoveIR(stock))
    placed = moved.positioned(10, 20, 30, Anchor.TOP)
    assert isinstance(placed.geometry, Position3DIR)
    assert placed.geometry.source is moved
    assert placed.geometry.target == (10, 20, 30)
    assert placed.geometry.anchor is Anchor.TOP
    assert placed.geometry.displacement() == (5, 18, 21)
    assert placed.origin_coordinates() == (10, 20, 24)
