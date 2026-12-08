"""Automatic declarations are inputs, not aliases for expressions."""

import re
from pathlib import Path

from cbpf.forge import Forge


def test_derived_and_private_values_keep_dependencies():
    model = Forge().load_model(
        "from cbpf import Box, num\n"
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
        "from cbpf import Box, Parameter\n"
        "size_mm = 50\n"
        "derived = Parameter('radius_mm', size_mm / 2)\n"
        "alias = derived\n"
        "model = Box(size_mm, derived, alias)\n"
    )
    assert [p.name for p in model.parameters] == ["size_mm", "radius_mm"]


def test_dimensioned_constant_alias_is_not_an_input():
    model = Forge().load_model(
        "from cbpf import Box\nPITCH_CM = 10\n"
        "width_mm = PITCH_CM\nmodel = Box(width_mm, 20, 10)\n"
    )
    assert model.parameters == ()
    assert model.objects[0].geometry.length.evaluate() == 100


def test_authoring_guide_examples_are_executable():
    path = Path(__file__).resolve().parents[2] / "model-authoring.md"
    examples = re.findall(r"```python\n(.*?)```", path.read_text(), re.DOTALL)
    expected = [
        {"size_mm"},
        {"width_mm", "thickness_mm"},
        {"width_mm", "thickness_mm"},
        {
            "length_mm",
            "width_mm",
            "thickness_mm",
            "hole_diameter_mm",
            "hole_spacing_x_mm",
            "hole_spacing_y_mm",
        },
        set(),
        {
            "flange_diameter_mm",
            "flange_thickness_mm",
            "hub_diameter_mm",
            "hub_height_mm",
            "bore_diameter_mm",
            "bolt_diameter_mm",
            "bolt_circle_mm",
            "bolt_count",
        },
        {"inner_corner_size_mm"},
        set(),  # Reusable hole composition uses only literal dimensions.
        {"depth_mm"},  # Historical datum follows the original extrusion input.
        {"wall_mm", "boss_height_mm"},  # Native Boss dimensions and shell support.
        {"size_mm", "installed"},  # Configuration uses exact editable parameters.
        {"width_mm"},  # Compensation leaves the original standalone input.
        {"diameter_mm"},  # Profile selection does not publish policy fields.
    ]
    assert len(examples) == len(expected)
    for source, names in zip(examples, expected, strict=True):
        model = Forge().load_model(source)
        assert {p.name for p in model.parameters} == names
        assert len(model.objects) == 1
