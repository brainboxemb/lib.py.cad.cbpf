"""Qualified primitive datums use local supports, not world bounds."""

import pytest

from forge.ir.parameter import ParameterIR
from forge.ir.primitives3d import BoxIR, ConeIR, CylinderIR, SphereIR
from forge.ir.scalar import BinaryIR, LiteralIR, scalar_value
from forge.ir.shape import Reference, ShapeIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Anchor, Axis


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
    owner = ShapeIR(ConeIR(10, 2, 20))
    reference = Reference(owner, "top")
    assert reference.primitive_datum() is None
    with pytest.raises(ForgeError, match="Expected a primitive datum"):
        reference.frame()
