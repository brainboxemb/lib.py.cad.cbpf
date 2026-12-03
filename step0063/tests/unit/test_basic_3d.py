"""Contract tests for native cone and torus primitive intent."""

import math

import pytest

from forge import Anchor, Axis, Cone, ForgeError, Parameter, Torus, Vector
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR
from forge.ir.scalar import scalar_value


@pytest.mark.parametrize(
    "kwargs",
    [{"d": 0, "h": 30}, {"d": 40, "h": -1}, {"d": 40, "h": 30, "top_d": -1}],
)
def test_invalid_cone(kwargs):
    with pytest.raises(ForgeError):
        Cone(**kwargs)


@pytest.mark.parametrize("major,minor", [(0, 5), (30, 0), (5, 5), (5, 6)])
def test_invalid_torus(major, minor):
    with pytest.raises(ForgeError):
        Torus(major=major, minor=minor)


@pytest.mark.parametrize("anchor", list(Anchor))
@pytest.mark.parametrize("top", [0, 10, 40, 60])
def test_oriented_cone_bounds(anchor, top):
    d = Parameter("d_mm", 40)
    h = Parameter("h_mm", 30)
    direction = Vector(1, -2, 3)
    shape = Cone(d=d, h=h, top_d=top, axis=direction, anchor=anchor)
    ir = shape.to_ir()
    axis = direction.unit_vector()
    expected = []
    for side, u in zip(anchor.vector, axis, strict=True):
        s = math.sqrt(1 - u**2)
        low = min(-20 * s, 30 * u - top * s / 2)
        high = max(20 * s, 30 * u + top * s / 2)
        expected.append(-side * (high - low) / 2)
    assert tuple(map(scalar_value, ir.primitive_center_coordinates())) == pytest.approx(
        expected
    )
    model = ModelIR((ir,))
    assert {p.name for p in model.parameters} == {"d_mm", "h_mm"}
    (step,) = ShapeTranslator().translate(model)
    command = step.command.to_dict()
    assert command["command"] == "solid.cone"
    assert command["params"]["diameter"] == "d_mm"
    assert command["params"]["height"] == "h_mm"
    assert command["params"]["top_diameter"] == top


def test_torus_bottom_symbolic_native_center():
    shape = Torus(major=30, minor=Parameter("minor_mm", 5), anchor=Anchor.BOTTOM)
    (step,) = ShapeTranslator().translate(ModelIR((shape.to_ir(),)))
    command = step.command.to_dict()
    assert command["command"] == "solid.torus"
    assert command["params"]["major"] == 30
    assert command["params"]["minor"] == "minor_mm"
    assert command["params"]["center"] == [0, 0, "(-(-minor_mm))"]


def test_frustum_axis_x_center():
    shape = Cone(d=40, h=30, top_d=60, axis=Axis.X)
    (step,) = ShapeTranslator().translate(ModelIR((shape.to_ir(),)))
    assert step.command.to_dict()["params"]["base"] == [-15, 0, 0]
