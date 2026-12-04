"""Neutral IR owns support dimensions and authored origins without frontend."""

import pytest

from forge.ir import (
    BodyMoveIR,
    BooleanIR,
    BoxIR,
    ConeIR,
    CylinderIR,
    ShapeIR,
    SphereIR,
    TorusIR,
)
from forge.ir.operations.origin import AuthoredOriginIR
from forge.ir.parameter import ParameterIR
from forge.ir.primitives3d import PrimitiveGeometryIR
from forge.ir.scalar import LiteralIR, scalar_value
from forge.shared.geometry import Anchor, Axis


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
    shape = ShapeIR(primitive)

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
    left = ShapeIR(BoxIR(20, 20, 10), position=(3, 4, 5))
    right = ShapeIR(BoxIR(8, 8, 8), position=(2, 1, 0))
    joined = ShapeIR(BooleanIR(left, right))
    offset = ParameterIR("offset_mm", LiteralIR(7), "mm")
    moved = ShapeIR(BodyMoveIR(joined, (offset, 0, 0)))

    assert isinstance(joined.geometry, AuthoredOriginIR)
    assert joined.geometry.origin_coordinates() == (3, 4, 5)
    assert isinstance(moved.geometry, AuthoredOriginIR)
    xyz = moved.geometry.origin_coordinates()
    assert tuple(scalar_value(v) for v in xyz) == (10, 4, 5)
    assert xyz[0].to_dict()["type"] != "literal"
    assert moved.origin_coordinates() == xyz
