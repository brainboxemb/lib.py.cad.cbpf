"""Automatic declarations are inputs, not aliases for expressions."""

from forge.forge import Forge


def test_derived_and_private_values_keep_dependencies():
    model = Forge().load_model(
        "from forge import Box, num\n"
        "size_mm = 50\n"
        "radius_mm = size_mm / 2\n"
        "_height_mm = radius_mm / 5\n"
        "alias_mm = size_mm\n"
        "_snapshot = num(size_mm)\n"
        "model = Box(alias_mm, radius_mm, _height_mm)\n"
    )
    assert [p.name for p in model.parameters] == ["size_mm"]
    geometry = model.objects[0].geometry
    assert geometry.length.evaluate() == 50
    assert geometry.width.evaluate() == 25
    assert geometry.height.evaluate() == 5


def test_explicit_dependent_and_alias_identity():
    model = Forge().load_model(
        "from forge import Box, Parameter\n"
        "size_mm = 50\n"
        "derived = Parameter('radius_mm', size_mm / 2)\n"
        "alias = derived\n"
        "model = Box(size_mm, derived, alias)\n"
    )
    assert [p.name for p in model.parameters] == ["size_mm", "radius_mm"]


def test_dimensioned_constant_alias_is_not_an_input():
    model = Forge().load_model(
        "from forge import Box\nPITCH_CM = 10\n"
        "width_mm = PITCH_CM\nmodel = Box(width_mm, 20, 10)\n"
    )
    assert model.parameters == ()
    assert model.objects[0].geometry.length.evaluate() == 100
