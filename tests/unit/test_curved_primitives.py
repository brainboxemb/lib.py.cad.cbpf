import math
from dataclasses import FrozenInstanceError

import pytest

from cbpf import Axis, Cylinder, ForgeError, Sphere, Vector
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import CylinderIR, Shape3DIR, SphereIR
from cbpf.ir.shape import Move3DIR


def test_neutral_primitives() -> None:
    assert Cylinder(d=10, h=20).to_ir() == Shape3DIR(CylinderIR(10, 20))
    assert Cylinder(d=10, h=20, axis="X").to_ir() == Shape3DIR(
        CylinderIR(10, 20, Axis.X)
    )
    assert Sphere(10).to_ir() == Shape3DIR(SphereIR(10))
    sphere = Sphere(10)
    moved = sphere.move(x=3).to_ir()
    assert moved.geometry == Move3DIR(sphere.to_ir(), (3, 0, 0))
    assert moved.geometry.source is sphere.to_ir()
    assert moved.center_position() == (3, 0, 0)
    assert Axis.X.value == "X"
    vector = Vector(2, 2, 0)
    assert vector.unit_vector() == pytest.approx(
        (1 / math.sqrt(2), 1 / math.sqrt(2), 0)
    )
    assert (vector.x, vector.y, vector.z) == (2, 2, 0)
    assert Cylinder(d=10, h=20, axis=vector).to_ir().to_dict()["geometry"] == {
        "type": "cylinder",
        "diameter": 10,
        "height": 20,
        "axis": [2, 2, 0],
    }
    with pytest.raises(FrozenInstanceError):
        setattr(vector, "x", 5)


@pytest.mark.parametrize("scale", [1e-300, 1.0, 1e300])
def test_vector_direction_scaling(scale) -> None:
    assert Vector(scale, scale, 0).unit_vector() == pytest.approx(
        (1 / math.sqrt(2), 1 / math.sqrt(2), 0)
    )


@pytest.mark.parametrize("bad", [True, "1", None, float("inf"), float("nan"), 10**1000])
def test_invalid_vector(bad) -> None:
    with pytest.raises(ForgeError, match="XYZ components"):
        Vector(bad, 0, 0)


@pytest.mark.parametrize("axis", [Vector(0, 0, 0), "x", "bad", (1, 1, 0), None])
def test_invalid_axis(axis) -> None:
    with pytest.raises(ForgeError) as caught:
        Cylinder(d=10, h=20, axis=axis)
    assert caught.value.code == "INVALID_AXIS"


@pytest.mark.parametrize("bad", [0, -1, True, None, "10", float("inf"), float("nan")])
def test_invalid_primitive_dimensions(bad) -> None:
    for build in (
        lambda: Cylinder(d=bad, h=20),
        lambda: Cylinder(d=10, h=bad),
        lambda: Sphere(bad),
        lambda: CylinderIR(bad, 20),
        lambda: SphereIR(bad),
    ):
        with pytest.raises(ForgeError) as caught:
            build()
        assert caught.value.code == "INVALID_DIMENSION"


def test_diagonal_cylinder_center_and_direction() -> None:
    shape = Cylinder(d=10, h=20, axis=Vector(1, 1, 0)).move(x=4, z=2)
    command = ShapeTranslator().translate_shape(shape.to_ir())[0].command
    params = command.to_dict()["params"]
    assert params["base"] == pytest.approx(
        (4 - 10 / math.sqrt(2), -10 / math.sqrt(2), 2)
    )
    assert params["axis"] == pytest.approx((1 / math.sqrt(2), 1 / math.sqrt(2), 0))
