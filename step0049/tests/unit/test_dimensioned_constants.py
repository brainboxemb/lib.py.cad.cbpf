"""Source conventions and unit-role checks for non-editable literals."""

import math

import pytest

from forge import ForgeError
from forge.backend.solidcraft.translators.parameters import translate_parameters
from forge.forge import Forge


def test_dimensioned_constant_pattern_count():
    model = Forge().load_model(
        "from forge import Box, Parameter, cadmath\n"
        "PITCH_MM = 100\n"
        "length_mm = 250\n"
        "count = Parameter(\"count\", cadmath.floor(length_mm / PITCH_MM))\n"
        "model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM)\n"
    )
    assert [p.name for p in model.parameters] == ["length_mm", "count"]
    commands = translate_parameters(model.parameters)
    assert commands[-1].expected_value == 2
    assert commands[-1].to_dict()["params"]["expression"] == (
        "floor((length_mm / 100 mm))"
    )


@pytest.mark.parametrize(
    "name,value,canonical",
    [
        ("PITCH_MM", 100, 100),
        ("PITCH_CM", 10, 100),
        ("PITCH_M", 0.1, 100),
        ("PITCH_IN", 2, 50.8),
        ("PITCH_FT", 1, 304.8),
        ("ANGLE_DEG", 90, 90),
        ("ANGLE_RAD", math.pi / 2, 90),
    ],
)
def test_module_constant_canonical_number(name, value, canonical):
    model = Forge().load_model(
        f"from forge import Box, num\n{name} = {value!r}\n"
        f"assert abs(num({name}) - {canonical!r}) < 1e-10\n"
        "COUNT = 5\nREPEAT_COUNT = 5\n"
        "assert type(COUNT) is int and type(REPEAT_COUNT) is int\n"
        "assert list(range(COUNT)) == list(range(REPEAT_COUNT))\n"
        "Box(10, 6, 4)\n"
    )
    assert model.parameters == ()


def test_constant_parameter_display_units_are_not_double_scaled():
    model = Forge().load_model(
        "from forge import Box, Parameter, num\nPITCH_CM = 10\n"
        "width_cm = Parameter(\"width_cm\", PITCH_CM)\n"
        "assert num(width_cm) == 100\nBox(width_cm, 20, 10)\n"
    )
    (parameter,) = model.parameters
    assert parameter.name == "width_cm"
    assert parameter.evaluate() == 100
    (command,) = translate_parameters(model.parameters)
    assert command.to_dict()["params"]["expression"] == "10 cm"


def test_incompatible_dimensioned_constant_rejected():
    with pytest.raises(ForgeError) as caught:
        Forge().load_model(
            "from forge import Box\nANGLE_DEG = 45\nBox(ANGLE_DEG, 4, 5)"
        )
    assert caught.value.code == "PARAMETER_UNIT_MISMATCH"
    assert caught.value.phase == "model_definition"


def test_global_constant_usable_in_function_root():
    model = Forge().load_model(
        "from forge import Box\nPITCH_CM = 10\n"
        "def build(length_mm=250):\n"
        "    return Box(length_mm - PITCH_CM, 10, 4)\n"
        "model = build()\n"
    )
    assert [p.name for p in model.parameters] == ["length_mm"]
    assert model.objects[0].geometry.length.evaluate() == 150
