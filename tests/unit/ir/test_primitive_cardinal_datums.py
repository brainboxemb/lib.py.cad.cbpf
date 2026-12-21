"""Qualified primitive datums use local supports, not world bounds."""

from dataclasses import dataclass

import pytest

from cbpf.ir.operations.history import Continuity, Relation
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR, TorusIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR, ScalarXYZ
from cbpf.ir.scalar import BinaryIR, LiteralIR, scalar_value
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyRenameIR,
    BodyRotateIR,
    Move3DIR,
    Position3DIR,
    PrimitivePlacementIR,
    Reference,
    ScaleIR,
    Shape3DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis
from cbpf.shared.geometry.scale_pivot import ScalePivot


@pytest.mark.parametrize(
    ("name", "point", "normal"),
    [
        ("top", (20, 0, 0), (1, 0, 0)),
        ("bottom", (-20, 0, 0), (-1, 0, 0)),
        ("right", (0, 0, -5), (0, 0, -1)),
        ("left", (0, 0, 5), (0, 0, 1)),
        ("front", (0, -5, 0), (0, -1, 0)),
        ("back", (0, 5, 0), (0, 1, 0)),
    ],
)
def test_rotated_cylinder_support_is_local(name, point, normal):
    """Given: A diameter-10, height-40 cylinder with its axis along X.
    When: Resolve the six authored local cardinal datums.
    Then: The axial and radial distances follow its orientation, not its AABB.
    """
    owner = Shape3DIR(CylinderIR(10, 40, Axis.X))
    reference = Reference(owner, name)
    datum = reference.primitive_datum()
    assert datum is not None
    origin, basis = datum
    assert tuple(map(scalar_value, origin)) == point
    assert basis.z == normal
    assert reference.frame().point == point
    assert reference.frame().z == normal


def test_symbolic_primitive_datum_retains_literal_inspection_boundary():
    """Given: A box anchored at the bottom with an editable height.
    When: Resolve authored support and request its direct numeric frame.
    Then: Support remains editable while numeric inspection still rejects.
    """
    height = ParameterIR("height_mm", LiteralIR(10), "mm")
    owner = Shape3DIR(BoxIR(20, 30, height), anchor=Anchor.BOTTOM)
    reference = Reference(owner, "top")
    datum = reference.primitive_datum()
    assert datum is not None
    origin, basis = datum
    assert scalar_value(origin[2]) == 10
    assert basis.z == (0, 0, 1)
    assert reference.extrusion_datum() == datum
    with pytest.raises(ForgeError) as error:
        reference.frame()
    assert error.value.code == "SYMBOLIC_GEOMETRY_UNSUPPORTED"


def test_symbolic_sphere_support_preserves_qualified_expression():
    """Given: A sphere with an editable radius.
    When: Resolve its authored top support.
    Then: Preserve the prior symbolic diameter/2 form and radius dependency.
    """
    radius = ParameterIR("radius_mm", LiteralIR(7), "mm")
    datum = Reference(Shape3DIR(SphereIR(radius)), "top").primitive_datum()
    assert datum is not None
    origin, _ = datum
    height = origin[2]
    assert isinstance(height, BinaryIR)
    assert height.right == LiteralIR(0.5)
    assert isinstance(height.left, BinaryIR)
    assert height.left.left is radius
    assert height.left.right == LiteralIR(2)
    assert scalar_value(height) == 7


def test_unsupported_primitive_does_not_infer_support_from_bounds():
    """Given: A cone with valid world bounds.
    When: Request a cardinal primitive support.
    Then: No qualified support is inferred and direct frame still rejects.
    """
    owner = Shape3DIR(ConeIR(10, 20, 2))
    reference = Reference(owner, "top")
    assert reference.primitive_datum() is None
    with pytest.raises(ForgeError, match="Expected a primitive datum"):
        reference.frame()


@dataclass(frozen=True)
class _IndependentPrimitive(PrimitiveGeometryIR):
    """Test-only analytic primitive, deliberately absent from engine mappings."""

    def half_extents(self) -> ScalarXYZ:
        """Supply authored bounds through the existing primitive contract."""
        return (3, 5, 7)

    def local_cardinal_half_extents(self) -> ScalarXYZ:
        """Supply qualified local cardinal distances for this test object."""
        return self.half_extents()

    def to_dict(self) -> dict[str, object]:
        """Retain a distinct test-only operation identity."""
        return {"type": "independent_primitive"}


def test_analytic_primitive_contract_is_not_a_closed_type_union():
    """Given: A test primitive implementing the analytic contract.
    When: Apply bounds anchors, movement and absolute placement.
    Then: Resolve authored cardinal datums without a new Shape3DIR type case.
    """
    primitive = _IndependentPrimitive()
    owner = Shape3DIR(primitive, anchor=Anchor.BOTTOM)
    assert owner.primitive_geometry() is primitive
    assert owner.center_position() == (0, 0, 7)
    assert Reference(owner, "top").frame().point == (0, 0, 14)
    moved = owner.translated(2, 4, 6)
    assert isinstance(moved.geometry, Move3DIR)
    assert moved.geometry.source is owner
    assert moved.geometry.offset == (2, 4, 6)
    assert moved.primitive_geometry() is primitive
    assert moved.origin_position() == (2, 4, 6)
    assert Reference(moved, "top").frame().point == (2, 4, 20)
    placed = moved.positioned(1, 2, 3, anchor=Anchor.TOP)
    assert placed.primitive_geometry() is primitive
    assert isinstance(placed.geometry, Position3DIR)
    assert placed.geometry.source is moved
    assert placed.geometry.target == (1, 2, 3)
    assert placed.geometry.anchor is Anchor.TOP
    assert Reference(placed, "top").frame().point == (1, 2, 3)


def test_attachment_does_not_infer_a_mapping_for_an_unknown_primitive():
    """Given: A primitive without a qualified orientation mapping.
    When: Mate its bottom datum to an independent support.
    Then: Reject attachment without inferring an equivalent primitive.
    """
    body = Shape3DIR(_IndependentPrimitive())
    support = Shape3DIR(BoxIR(20, 20, 20))
    with pytest.raises(ForgeError, match="Relative attachment is not qualified"):
        AttachmentIR(Reference(support, "right"), Reference(body, "bottom"))


@pytest.mark.parametrize(
    ("operation_type", "relation", "kind"),
    [
        (AttachmentIR, Relation.ATTACH, "attachment"),
        (AlignmentIR, Relation.ALIGN, "alignment"),
    ],
)
def test_relative_primitive_placement_shares_exact_participants_and_frames(
    operation_type, relation, kind
):
    """Given: A bottom-anchored child placed on a box's upper datum.
    When: Apply the existing attachment or alignment and move the result.
    Then: Preserve the same participant contract and authored datum coordinates.
    """
    child = Shape3DIR(BoxIR(4, 6, 8), anchor=Anchor.BOTTOM)
    support = Shape3DIR(BoxIR(60, 40, 10))
    child_ref = Reference(child, "bottom")
    target_ref = Reference(support, "top")
    operation = operation_type(target_ref, child_ref)
    assert isinstance(operation, PrimitivePlacementIR)
    operands = operation.operands()
    assert operands.by_role("receiver")[0] is child
    assert operands.by_role("support")[0] is support
    assert operands.by_role("child_reference")[0] is child_ref
    assert operands.by_role("support_reference")[0] is target_ref
    assert operation.lineage().relation is relation
    assert operation.lineage().continuity is Continuity.BOUNDARY
    assert operation.to_dict() == {
        "type": kind,
        "target": target_ref.to_dict(),
        "child": child_ref.to_dict(),
    }

    placed = Shape3DIR(operation)
    assert placed.origin_coordinates() == (0, 0, 5)
    assert placed.center_position() == (0, 0, 9)
    assert Reference(placed, "bottom").frame().point == (0, 0, 5)
    assert Reference(placed, "top").frame().point == (0, 0, 13)
    assert placed.primitive_geometry() == child.geometry
    moved = placed.translated(2, 3, 4)
    assert isinstance(moved.geometry, Move3DIR)
    assert moved.geometry.source is placed
    assert moved.relative_placement() is operation
    assert moved.operations.ordered() == (operation, moved.geometry)
    assert Reference(moved, "bottom").frame().point == (2, 3, 9)
    assert moved.center_position() == (2, 3, 13)
    assert moved.orientation_frame() == placed.orientation_frame()
    assert moved.primitive_geometry() == child.geometry
    moved_again = moved.translated(1, -2, 3)
    assert isinstance(moved_again.geometry, Move3DIR)
    assert moved_again.geometry.source is moved
    assert Reference(moved_again, "top").frame().point == (3, 1, 20)
    assert child.origin_coordinates() == (0, 0, 0)
    with pytest.raises(ForgeError, match="Reattachment|Repeated relative placement"):
        operation_type(Reference(support, "top"), Reference(moved, "bottom"))


@pytest.mark.parametrize(
    "primitive, expected",
    [
        (BoxIR(6, 4, 8), (3, 2, 4)),
        (CylinderIR(6, 8), (3, 3, 4)),
        (SphereIR(3), (3, 3, 3)),
        (TorusIR(5, 2), (7, 7, 2)),
    ],
)
def test_scale_pivot_anchored_center(primitive, expected):
    """Given: A centrally symmetric primitive anchored at a bounds corner.
    When: Resolve the associated center before scaling.
    Then: Preserve the exact relative center, not the constructor anchor.
    """
    shape = Shape3DIR(primitive, anchor=Anchor.FRONT_BOTTOM_LEFT)
    intent = ScaleIR(shape, 2, ScalePivot.center())
    assert intent.pivot_coordinates() == expected


@pytest.mark.parametrize("primitive", [CylinderIR(6, 8), SphereIR(3), TorusIR(5, 2)])
def test_scale_pivot_nonmaterial_bounds_corner(primitive):
    """Given: A symmetric primitive without a supported material corner.
    When: Select a bounds vertex.
    Then: Refuse the corner instead of inferring material topology.
    """
    with pytest.raises(ForgeError, match="original Box") as error:
        ScaleIR(Shape3DIR(primitive), 2, ScalePivot.vertex(Anchor.BACK_TOP_RIGHT))
    assert error.value.code == "INVALID_SCALE"


def test_scale_pivot_relative_vector_through_ordered_transforms():
    """Given: A corner-anchored box, moved, rotated and nonuniformly scaled.
    When: Resolve its original opposite corner.
    Then: Preserve the original material point through all three operations.
    """
    stock = Shape3DIR(BoxIR(6, 4, 8), anchor=Anchor.FRONT_BOTTOM_LEFT)
    shift = ParameterIR("shift_mm", LiteralIR(10), "mm")
    moved = Shape3DIR(Move3DIR(stock, (shift, 20, 30)))
    rotated = Shape3DIR(BodyRotateIR(moved, (0, 0, 90)))
    scaled = Shape3DIR(ScaleIR(rotated, (2, 3, 1), (10, 20, 30)))
    point = ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
    actual = ScaleIR(scaled, 1, point).pivot_coordinates()
    assert tuple(map(scalar_value, actual)) == (2, 38, 38)


@pytest.mark.parametrize("kind", ["cone", "rename", "unknown"])
def test_scale_pivot_unsupported_producer(kind):
    """Given: A primitive without a supported pivot or an unsupported operation.
    When: Select the associated center.
    Then: Refuse rather than following an arbitrary source dependency.
    """
    if kind == "cone":
        shape = Shape3DIR(ConeIR(6, 8))
    elif kind == "rename":
        shape = Shape3DIR(BodyRenameIR(Shape3DIR(BoxIR(6, 4, 8)), "Stock"))
    else:
        shape = Shape3DIR(_IndependentPrimitive())
    with pytest.raises(ForgeError, match="stable symmetric primitive") as error:
        ScaleIR(shape, 2, ScalePivot.center())
    assert error.value.code == "INVALID_SCALE"


def test_literal_primitive_move_retains_seed_and_datums():
    """Given: A bottom-anchored primitive with two literal Move operations.
    When: Inspect the exact history and resolve its local cardinal references.
    Then: Keep both offsets and the original seed, without changing its anchor.
    """
    primitive = BoxIR(10, 12, 8)
    seed = Shape3DIR(primitive, position=(1, 2, 3), anchor=Anchor.BOTTOM)
    first = Move3DIR(seed, (4, 0, 0))
    moved_x = Shape3DIR(first)
    second = Move3DIR(moved_x, (0, -2, 5))
    moved = Shape3DIR(second)
    assert moved.operations.ordered() == (primitive, first, second)
    assert moved.operations[0] is primitive
    assert moved.operations[1] is first
    assert moved.operations[2] is second
    placement = moved.literal_primitive_placement()
    assert placement is not None
    original, displacement = placement
    assert original is seed
    assert displacement == (4, -2, 5)
    assert moved.origin_coordinates() == (5, 0, 8)
    assert moved.center_position() == (5, 0, 12)
    assert moved.primitive_geometry() is primitive
    assert Reference(moved, "bottom").frame().point == (5, 0, 8)
    assert Reference(moved, "top").frame().point == (5, 0, 16)
    assert Reference(moved, "top").primitive_datum() == (
        (5, 0, 16),
        moved.orientation_frame().cardinal((0, 0, 1)),
    )
    assert seed.origin_coordinates() == (1, 2, 3)


def test_literal_move_preserves_analytic_attachment_and_naming():
    """Given: A moved Box support and moved Box child with exact identities.
    When: Attach the child to the support's top with a local offset.
    Then: Resolve analytically and retain the original Box naming eligibility.
    """
    base = Shape3DIR(BoxIR(60, 40, 10))
    support = Shape3DIR(Move3DIR(base, (2, 3, 4)))
    child_seed = Shape3DIR(BoxIR(4, 6, 8))
    child = Shape3DIR(Move3DIR(child_seed, (10, 0, 0)))
    attachment = AttachmentIR(
        Reference(support, "top"), Reference(child, "bottom"), (5, 6)
    )
    assert not attachment.requires_observed_support
    assert attachment.target.owner is support
    assert attachment.child.owner is child
    assert support.literal_primitive_geometry() is base.geometry
    assert child.literal_primitive_geometry() is child_seed.geometry
    assert support.geometry.allows_feature_name()
    moved_symbolic = Move3DIR(base, (ParameterIR("shift_mm", LiteralIR(2), "mm"), 0, 0))
    assert not moved_symbolic.allows_feature_name()
    assert Reference(Shape3DIR(attachment), "bottom").frame().point == (7, 9, 9)
