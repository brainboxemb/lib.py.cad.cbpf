"""Qualified primitive datums use local supports, not world bounds."""

from dataclasses import dataclass

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR, ScalarXYZ
from cbpf.ir.scalar import BinaryIR, LiteralIR, scalar_value
from cbpf.ir.shape import AttachmentIR, BooleanIR, Reference, ShapeIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis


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
    owner = ShapeIR(CylinderIR(10, 40, Axis.X))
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
    owner = ShapeIR(BoxIR(20, 30, height), anchor=Anchor.BOTTOM)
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
    datum = Reference(ShapeIR(SphereIR(radius)), "top").primitive_datum()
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
    owner = ShapeIR(ConeIR(10, 20, 2))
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
    """Exercise generic placement and datums without adding a ShapeIR case."""
    primitive = _IndependentPrimitive()
    owner = ShapeIR(primitive, anchor=Anchor.BOTTOM)
    assert owner.primitive_geometry() is primitive
    assert owner.center_position() == (0, 0, 7)
    assert Reference(owner, "top").frame().point == (0, 0, 14)
    moved = owner.translated(2, 4, 6)
    assert moved.geometry is primitive
    assert moved.position == (2, 4, 6)
    assert Reference(moved, "top").frame().point == (2, 4, 20)
    placed = moved.positioned(1, 2, 3, anchor=Anchor.TOP)
    assert placed.geometry is primitive
    assert Reference(placed, "top").frame().point == (1, 2, 3)


@pytest.mark.parametrize("operation", ["standalone", "join", "cut"])
def test_unregistered_analytic_primitive_fails_at_backend_boundary(operation):
    """Do not infer a supported engine command from neutral analytic behavior."""
    body = ShapeIR(_IndependentPrimitive())
    stock = ShapeIR(BoxIR(30, 30, 30))
    root = (
        body if operation == "standalone" else ShapeIR(BooleanIR(stock, body, operation))
    )
    with pytest.raises(ForgeError, match="No solid translator") as caught:
        ShapeTranslator().translate(ModelIR((root,)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


def test_attachment_does_not_infer_a_mapping_for_an_unknown_primitive():
    """Require the primitive's explicit orientation behavior."""
    body = ShapeIR(_IndependentPrimitive())
    support = ShapeIR(BoxIR(20, 20, 20))
    with pytest.raises(ForgeError, match="Relative attachment is not qualified"):
        AttachmentIR(Reference(support, "right"), Reference(body, "bottom"))
