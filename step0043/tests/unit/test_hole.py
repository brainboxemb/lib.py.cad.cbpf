"""Offline receiver, depth and native command binding contracts."""

import pytest

from forge import Box, Depth, ForgeError, Hole, Parameter, Vector, feature
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


@pytest.mark.parametrize("depth", [Depth.THROUGH_ALL, 4])
def test_native_hole_plan(depth):
    body = Box(60, 40, 10, name="Plate")
    drilled = body - Hole(d=6, depth=depth, direction=Vector(0, 0, -2)).at(0, 0, 5)
    plan = ShapeTranslator().translate(ModelIR((drilled.to_ir(),)))
    assert len(plan) == 2
    params = {
        "position": [0, 0, 5],
        "direction": [0, 0, -1],
        "diameter": 6,
        "targets": ["Plate"],
    }
    if depth != Depth.THROUGH_ALL:
        params["depth"] = 4
    assert plan[1].bind(["Plate"]).to_dict() == {
        "command": "solid.hole",
        "params": params,
    }
    assert drilled.name == "Plate"
    assert drilled.to_ir().geometry.source is body.to_ir()


def test_parameter_and_named_hole():
    body = Box(60, 40, 10)
    with feature("mount") as mount:
        drilled = body - Hole(d=Parameter("bore_mm", 6), direction=Vector(0, 0, -1)).at(
            0, 0, 5
        )
    patterned = drilled.linear_pattern(feature=mount, count=3, spacing=15)
    model = ModelIR((patterned.to_ir(),))
    plan = ShapeTranslator().translate(model)
    assert model.parameters[0].name == "bore_mm"
    assert plan[1].named_feature == "mount"
    assert plan[1].bind(["Plate"]).to_dict()["params"]["diameter"] == "bore_mm"


@pytest.mark.parametrize("d", [0, -1, True])
def test_invalid_hole_diameter(d):
    with pytest.raises(ForgeError):
        Hole(d=d)


def test_hole_requires_placement_and_direction():
    with pytest.raises(ForgeError):
        Box(60, 40, 10) - Hole(d=6)
    with pytest.raises(ForgeError):
        Hole(d=6).at(0, 0, 5)
