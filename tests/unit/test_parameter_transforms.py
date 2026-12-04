import pytest

from forge import Axis, Box, ForgeError, Parameter
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


def test_symbolic_move_preserves_zero_default_and_native_history():
    offset = Parameter("offset_mm", 0)
    model = ModelIR((Box(20, 10, 4).move(x=offset).to_ir(),))
    assert model.parameters[0].name == "offset_mm"
    commands = ShapeTranslator().translate(model)
    assert commands[-1].bind(["Box"]).to_dict() == {
        "command": "solid.move",
        "params": {"bodies": ["Box"], "translate": ["offset_mm", 0, 0]},
    }


def test_symbolic_rotation_uses_degree_role_and_authored_pivot():
    angle = Parameter("angle", 0)
    shape = Box(20, 10, 4).move(x=30).rotate(Axis.Z, angle)
    model = ModelIR((shape.to_ir(),))
    assert model.parameters[0].unit == "deg"
    assert ShapeTranslator().translate(model)[-1].bind(["Box"]).to_dict() == {
        "command": "solid.move",
        "params": {
            "bodies": ["Box"],
            "axis": [0, 0, 1],
            "angle": "angle",
            "origin": [30, 0, 0],
        },
    }


def test_symbolic_absolute_position():
    offset = Parameter("offset_mm", 40)
    model = ModelIR((Box(20, 10, 4).move(x=10).at(x=offset).to_ir(),))
    command = ShapeTranslator().translate(model)[-1].bind(["Box"]).to_dict()
    assert command["params"]["translate"] == ["(offset_mm + -10 mm)", 0, 0]


def test_symbolic_angle_cannot_be_a_length():
    with pytest.raises(ForgeError, match="requires"):
        ModelIR((Box(20, 10, 4).rotate(z=Parameter("angle_mm", 30)).to_ir(),))
