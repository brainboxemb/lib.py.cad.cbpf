"""Source conventions and unit-role checks for non-editable literals."""

import math

import pytest

from cbpf import ForgeError
from cbpf.backend.solidcraft.translators.parameters import translate_parameters
from cbpf.forge import Forge


def test_dimensioned_constant_pattern_count():
    """Given: A fixed 100 mm pitch and an editable 250 mm length.
    When: Load a box pattern and translate its parameters.
    Then: Only length and count are editable; count is two and its expression
          retains the pitch.
    """
    model = Forge().load_model(
        "from cbpf import Box, Parameter, cadmath\n"
        "PITCH_MM = 100\n"
        "length_mm = 250\n"
        'count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))\n'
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
    """Given: A module constant in a declared length or angle unit.
    When: Load a model that checks its canonical value and ordinary integer constants.
    Then: The source assertions pass and no editable parameter is created.
    """
    model = Forge().load_model(
        f"from cbpf import Box, num\n{name} = {value!r}\n"
        f"assert abs(num({name}) - {canonical!r}) < 1e-10\n"
        "COUNT = 5\nREPEAT_COUNT = 5\n"
        "assert type(COUNT) is int and type(REPEAT_COUNT) is int\n"
        "assert list(range(COUNT)) == list(range(REPEAT_COUNT))\n"
        "Box(10, 6, 4)\n"
    )
    assert model.parameters == ()


def test_constant_parameter_display_units_are_not_double_scaled():
    """Given: A fixed 10 cm pitch used as an editable width.
    When: Load the box model and translate its parameter.
    Then: The width evaluates to 100 mm and the command expression remains 10 cm.
    """
    model = Forge().load_model(
        "from cbpf import Box, Parameter, num\nPITCH_CM = 10\n"
        'width_cm = Parameter("width_cm", PITCH_CM)\n'
        "assert num(width_cm) == 100\nBox(width_cm, 20, 10)\n"
    )
    (parameter,) = model.parameters
    assert parameter.name == "width_cm"
    assert parameter.evaluate() == 100
    (command,) = translate_parameters(model.parameters)
    assert command.to_dict()["params"]["expression"] == "10 cm"


def test_incompatible_dimensioned_constant_rejected():
    """Given: An angle constant supplied as a box dimension.
    When: Load the model.
    Then: Forge reports a parameter unit mismatch during model definition.
    """
    with pytest.raises(ForgeError) as caught:
        Forge().load_model("from cbpf import Box\nANGLE_DEG = 45\nBox(ANGLE_DEG, 4, 5)")
    assert caught.value.code == "PARAMETER_UNIT_MISMATCH"
    assert caught.value.phase == "model_definition"


def test_global_constant_usable_in_function_root():
    """Given: A fixed 10 cm pitch and a function root with a 250 mm default length.
    When: Load the function-root model.
    Then: Length is the only editable parameter and the box length is 150 mm.
    """
    model = Forge().load_model(
        "from cbpf import Box\nPITCH_CM = 10\n"
        "def build(length_mm=250):\n"
        "    return Box(length_mm - PITCH_CM, 10, 4)\n"
        "model = build()\n"
    )
    assert [p.name for p in model.parameters] == ["length_mm"]
    assert model.objects[0].geometry.length.evaluate() == 150
