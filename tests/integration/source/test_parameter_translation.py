"""Test parameter and geometry translation from public models to SolidCraft commands."""

from pathlib import Path

import pytest

from cbpf import Axis, Box, Parameter, cadmath, num
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.backend.solidcraft.translators.parameters import (
    native_scalar,
    translate_parameters,
)
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import Position3DIR


def test_function_roles_and_native_expressions():
    """Given: A width parameter and a dimensionless scale factor.
    When: Author the box and translate its minimum expression to SolidCraft.
    Then: The units and translated expression retain their intended roles.
    """
    width = Parameter("width_mm", 60)
    factor = Parameter("scale_ratio", 4)
    shape = Box(cadmath.min(width, 50), 20, width / cadmath.sqrt(factor))
    model = ModelIR((shape.to_ir(),))
    assert [p.unit for p in model.parameters] == ["mm", ""]
    expr = cadmath.min(width, 50)
    assert native_scalar(expr.ir) == "min(width_mm, 50 mm)"


@pytest.mark.parametrize(
    ("unit", "value", "canonical"),
    [("cm", 6, 60), ("m", 0.06, 60), ("in", 2, 50.8), ("ft", 1, 304.8)],
)
def test_length_unit_intent(unit, value, canonical):
    """Given: A length parameter expressed in a supported display unit.
    When: Build a box and translate the parameter to SolidCraft.
    Then: The canonical value and display unit are both retained.
    """
    width = Parameter(f"width_{unit}", value)
    model = ModelIR((Box(width + 2, 20, 10).to_ir(),))
    assert num(width) == pytest.approx(canonical)
    assert model.parameters[0].unit == unit
    command = translate_parameters(model.parameters)[0]
    assert command.expected_value == pytest.approx(canonical)
    assert command.to_dict()["params"]["expression"].endswith(f" {unit}")


def test_derived_display_unit_does_not_rescale_canonical_expression():
    """Given: A derived length expressed in centimetres.
    When: Evaluate and translate the subtraction expression.
    Then: The canonical value is 58 mm and the expression subtracts 2 mm.
    """
    width = Parameter("width_cm", 6)
    inner = Parameter("inner_cm", width - 2)
    model = ModelIR((Box(inner, 20, 10).to_ir(),))
    assert num(inner) == 58
    command = translate_parameters(model.parameters)[-1]
    assert command.to_dict()["params"]["expression"] == "(width_cm - 2 mm)"
    assert command.expected_value == 58


def test_reachable_parameters_and_native_expressions(tmp_path: Path):
    """Given: A model file with reachable and unused length parameters.
    When: Load the model and translate its parameters and shape.
    Then: Only reachable parameters and the expected commands are retained.
    """
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, Parameter\n"
        "width_mm = 60\n"
        "wall_mm = 3\n"
        'inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)\n'
        "unused_mm = 10\n"
        "Box(inner_mm, 40, wall_mm)\n",
        encoding="utf-8",
    )
    model = Forge().load_file_model(script)
    assert [p.name for p in model.parameters] == ["width_mm", "wall_mm", "inner_mm"]
    assert [p.evaluate() for p in model.parameters] == [60, 3, 54]
    assert [p.unit for p in model.parameters] == ["mm", "mm", "mm"]
    commands = translate_parameters(model.parameters)
    assert commands[-1].to_dict() == {
        "command": "parameters.add",
        "params": {
            "name": "inner_mm",
            "expression": "(width_mm - (2 * wall_mm))",
            "unit": "mm",
        },
    }
    command = ShapeTranslator().translate(model)[0].command.to_dict()
    assert command["params"] == {
        "length": "inner_mm",
        "width": 40,
        "height": "wall_mm",
        "center": [0, 0, 0],
        "operation": "new",
        "body_name": "Box",
    }


def test_symbolic_move_preserves_zero_default_and_native_history():
    """Given: A box with a symbolic displacement whose default is zero.
    When: Translate the authored model to SolidCraft commands.
    Then: The move command still references the displacement parameter.
    """
    offset = Parameter("offset_mm", 0)
    model = ModelIR((Box(20, 10, 4).move(x=offset).to_ir(),))
    assert model.parameters[0].name == "offset_mm"
    commands = ShapeTranslator().translate(model)
    assert commands[-1].bind(["Box"]).to_dict() == {
        "command": "solid.move",
        "params": {"bodies": ["Box"], "translate": ["offset_mm", 0, 0]},
    }


def test_symbolic_rotation_uses_degree_role_and_authored_pivot():
    """Given: A displaced box and a symbolic rotation.
    When: Translate the rotation to SolidCraft.
    Then: The angle has degree units and the command retains the pivot.
    """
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
    """Given: A displaced box and a symbolic absolute position.
    When: Translate the absolute placement to SolidCraft.
    Then: The command compensates for the previous displacement.
    """
    offset = Parameter("offset_mm", 40)
    source = Box(20, 10, 4).move(x=10)
    intent = source.at(x=offset).to_ir()
    assert isinstance(intent.geometry, Position3DIR)
    assert intent.geometry.source is source.to_ir()
    assert intent.geometry.target[0] is offset.ir
    model = ModelIR((intent,))
    command = ShapeTranslator().translate(model)[-1].bind(["Box"]).to_dict()
    assert command["params"]["translate"] == ["(offset_mm + -10 mm)", 0, 0]
