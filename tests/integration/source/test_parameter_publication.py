"""Test preprocessing and editable parameter publication through source collaboration."""

import ast
import re
from pathlib import Path

from cbpf.compilation.parser import parameter_candidates
from cbpf.compilation.preprocessor import BINDING_NAME, preprocess_model
from cbpf.forge import Forge
from cbpf.frontend.parameters import (
    Expression,
    Parameter,
    bind_parameter,
    half,
    num,
)


def test_preprocessor_keeps_ordinary_python_scopes():
    """Given: A script with editable inputs, derived values and ordinary Python scopes.
    When: Parse, preprocess and execute the script with the parameter binder.
    Then: Six candidates are found; derived values, constants and local values retain the asserted types and values.
    """
    source = """
width_mm = 60
wall_mm: float = 3
inner_mm = width_mm - 2 * wall_mm
CLEARANCE = 2
_count = 5
_offset = half(width_mm)
enabled = True
items = [1, 2]
def helper(d):
    local = 10
    return d + local
for i in range(2):
    counter = i
result = helper(inner_mm)
"""
    tree = ast.parse(source, filename="model.py")
    assert len(parameter_candidates(tree)) == 6
    context = {BINDING_NAME: bind_parameter, "half": half}
    exec(compile(preprocess_model(tree), "model.py", "exec"), context)
    assert isinstance(context["inner_mm"], Expression)
    assert not isinstance(context["inner_mm"], Parameter)
    assert not isinstance(context["result"], Parameter)
    assert num(context["inner_mm"]) == 54
    assert num(context["result"]) == 64
    assert type(context["CLEARANCE"]) is int
    assert type(context["_count"]) is int
    assert isinstance(context["_offset"], Expression)
    assert context["enabled"] is True
    assert context["items"] == [1, 2]
    assert type(context["counter"]) is int
    assert type(context["i"]) is int


def test_preprocessor_evaluates_rhs_once():
    """Given: An assignment whose right-hand side records each invocation.
    When: Preprocess and execute the assignment.
    Then: The callable runs once and the editable width evaluates to 12.
    """
    calls = []

    def next_value():
        calls.append(1)
        return 12

    context = {BINDING_NAME: bind_parameter, "next_value": next_value}
    tree = preprocess_model(ast.parse("width_mm = next_value()"))
    exec(compile(tree, "model.py", "exec"), context)
    assert calls == [1]
    assert num(context["width_mm"]) == 12


def test_derived_and_private_values_keep_dependencies():
    """Given: A model with aliases, derived dimensions and a numeric snapshot.
    When: Load the public model source.
    Then: Only size_mm is published; the box dimensions evaluate to 50, 25 and 5.
    """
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
    """Given: An independent size and an explicitly named dependent parameter with an alias.
    When: Load the public model source.
    Then: Publish size_mm and radius_mm once each.
    """
    model = Forge().load_model(
        "from cbpf import Box, Parameter\n"
        "size_mm = 50\n"
        "derived = Parameter('radius_mm', size_mm / 2)\n"
        "alias = derived\n"
        "model = Box(size_mm, derived, alias)\n"
    )
    assert [p.name for p in model.parameters] == ["size_mm", "radius_mm"]


def test_dimensioned_constant_alias_is_not_an_input():
    """Given: A 10 cm uppercase constant assigned to a lowercase dimension name.
    When: Load a box using the alias.
    Then: No editable parameter is published and the length is 100 mm.
    """
    model = Forge().load_model(
        "from cbpf import Box\nPITCH_CM = 10\n"
        "width_mm = PITCH_CM\nmodel = Box(width_mm, 20, 10)\n"
    )
    assert model.parameters == ()
    assert model.objects[0].geometry.length.evaluate() == 100


def test_authoring_guide_examples_are_executable():
    """Given: The Python examples in the model authoring guide and their expected parameter sets.
    When: Load every example through Forge.
    Then: Each has the stated parameter names and exactly one model object.
    """
    path = Path(__file__).resolve().parents[3] / "docs/dhf/model-authoring.md"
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
        set(),  # Revolved named-ring selection uses literal dimensions.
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
