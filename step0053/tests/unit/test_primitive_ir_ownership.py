import pytest

from forge import Anchor, Axis, Box, Cone, Cylinder, Parameter, Sphere, Torus
from forge.ir.primitives3d import PrimitiveGeometryIR
from forge.ir.scalar import scalar_value


@pytest.mark.parametrize(
    ("shape", "extent"),
    [
        (Box(10, 20, 30), (5, 10, 15)),
        (Cylinder(d=10, h=20, axis=Axis.X), (10, 5, 5)),
        (Cone(d=10, h=20), (5, 5, 10)),
        (Sphere(r=5), (5, 5, 5)),
        (Torus(major=10, minor=2), (12, 12, 2)),
    ],
)
def test_primitive_owns_neutral_support(shape, extent):
    primitive = shape.to_ir().geometry
    assert isinstance(primitive, PrimitiveGeometryIR)
    assert primitive.half_extents() == pytest.approx(extent)
    assert primitive.anchor_offset(Anchor.BOTTOM) == pytest.approx(
        (0, 0, -extent[2])
    )
    assert shape.to_ir().orientation_frame() == primitive.orientation_frame()


def test_symbolic_support_retains_authored_parameter():
    primitive = Box(10, 20, Parameter("height_mm", 30)).to_ir().geometry
    z = primitive.anchor_offset(Anchor.TOP)[2]
    assert scalar_value(z) == 15
    assert z.to_dict()["type"] != "literal"
