import math

import pytest

from forge import Box, Parameter, num
from forge.backend.solidcraft.translators.parameters import translate_parameters
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("unit", "value", "canonical"),
    [("cm", 6, 60), ("m", 0.06, 60), ("in", 2, 50.8), ("ft", 1, 304.8)],
)
def test_length_unit_intent(unit, value, canonical):
    width = Parameter(f"width_{unit}", value)
    model = ModelIR((Box(width + 2, 20, 10).to_ir(),))
    assert num(width) == pytest.approx(canonical)
    assert model.parameters[0].unit == unit
    command = translate_parameters(model.parameters)[0]
    assert command.expected_value == pytest.approx(canonical)
    assert command.to_dict()["params"]["expression"].endswith(f" {unit}")


def test_derived_display_unit_does_not_rescale_canonical_expression():
    width = Parameter("width_cm", 6)
    inner = Parameter("inner_cm", width - 2)
    model = ModelIR((Box(inner, 20, 10).to_ir(),))
    assert num(inner) == 58
    command = translate_parameters(model.parameters)[-1]
    assert command.to_dict()["params"]["expression"] == "(width_cm - 2 mm)"
    assert command.expected_value == 58


def test_radians_use_canonical_degrees_in_rotation():
    angle = Parameter("angle_rad", math.pi / 2)
    model = ModelIR((Box(20, 10, 4).rotate(z=angle).to_ir(),))
    assert num(angle) == pytest.approx(90)
    assert model.parameters[0].unit == "rad"
