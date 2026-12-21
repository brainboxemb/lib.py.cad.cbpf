"""Test preprocessing and editable parameter publication through source collaboration."""

import ast
import json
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
    """Check current handbook model examples.

    Given: The handbook model fences and independently expected parameter sets.
    When: Load each identified source through Forge.
    Then: Every model fence has a unique identity, the expected inputs and one root.
    """
    path = Path(__file__).resolve().parents[3] / "docs/dhf/model-authoring.md"
    guide = path.read_text(encoding="utf-8")
    examples = re.findall(
        r"<!-- model-example: ([a-z0-9-]+) -->\n"
        r"```python\n(.*?)```",
        guide,
        re.DOTALL,
    )
    expected = {
        "basic-plate": {"length_mm", "width_mm", "thickness_mm", "bore_diameter_mm"},
        "component-plate": {"width_mm", "thickness_mm"},
        "radial-section": set(),
        "profile-selection": set(),
        "hole-pattern": set(),
    }
    # Every model fence must be identified, with no duplicate example IDs.
    assert len(examples) == len(re.findall(r"```python\n(.*?)```", guide, re.DOTALL))
    assert len(examples) == len(expected)
    assert {name for name, _ in examples} == expected.keys()
    for name, source in examples:
        model = Forge().load_model(source)
        assert {p.name for p in model.parameters} == expected[name], name
        assert len(model.objects) == 1, name


def test_previous_authoring_examples_preserve_model_contracts():
    """Preserve the original handbook model regressions.

    Given: The fourteen previous model sources and original expected parameters.
    When: Load each retained source through Forge.
    Then: Each publishes exactly its expected parameters and one model root.
    """
    root = Path(__file__).resolve().parents[2]
    path = root / "fixtures/model_authoring_regressions.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    assert len(cases) == 14
    assert len({case["name"] for case in cases}) == 14
    for case in cases:
        model = Forge().load_model(case["source"])
        expected = set(case["parameters"])
        assert {p.name for p in model.parameters} == expected, case["name"]
        assert len(model.objects) == 1, case["name"]
