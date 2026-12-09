"""Compile model.set without opening a native backend."""

import sys
from types import ModuleType

import pytest

from cbpf import Parameter
from cbpf.compilation.compiler import compile_model_source
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-PARAM-SET-SOURCE", id="TEST-PARAM-SET-SOURCE")
@pytest.mark.parametrize("declaration", ["250", "Parameter('length_mm', 250)"])
def test_model_set_keeps_original_input(declaration):
    """Given: Implicit or explicit length and dependent width.
    When: Author a post-construction edit.
    Then: Construction retains the original dependency and edit is separate.
    """
    model = compile_model_source(
        "from cbpf import Box, Parameter\n"
        f"length_mm = {declaration}\n"
        "model = Box(length_mm, length_mm / 10, 4)\n"
        "model.set(length_mm=50)\n",
        "model.py",
    )
    (parameter,) = model.parameters
    assert parameter.name == "length_mm" and parameter.evaluate() == 250
    geometry = model.objects[0].geometry
    assert geometry.length.evaluate() == 250
    assert geometry.width.evaluate() == 25
    assert model.parameter_edit_values == ((("length_mm", 50),),)
    assert model.to_dict()["parameter_edits"] == [
        {"changes": {"length_mm": {"type": "literal", "value": 50}}}
    ]


@pytest.mark.verifies("VER-PARAM-SET-SOURCE", id="TEST-PARAM-SET-SYMBOLIC")
def test_model_set_publishes_rhs_only_input():
    """Given: A driving input used only in the final edit.
    When: Link length to the driver, then change the driver.
    Then: Keep both declarations and the live expression, not a snapshot.
    """
    model = compile_model_source(
        "from cbpf import Box\n"
        "length_mm = 250\n"
        "target_length_mm = 50\n"
        "model = Box(length_mm, 27, 4)\n"
        "model.set(length_mm=target_length_mm + 5)\n"
        "model.set(target_length_mm=70)\n",
        "model.py",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "length_mm": 250,
        "target_length_mm": 50,
    }
    assert model.parameter_edit_values == (
        (("length_mm", 55),),
        (("target_length_mm", 70),),
    )
    change = model.to_dict()["parameter_edits"][0]["changes"]["length_mm"]
    assert change["operator"] == "+"
    assert change["left"]["name"] == "target_length_mm"


@pytest.mark.verifies("VER-PARAM-SET-SOURCE", id="TEST-PARAM-SET-INLINE")
def test_model_set_inline_explicit_driver():
    """Given: A real explicit Parameter authored only in the set call.
    When: Compile the model.
    Then: Preserve the driver declaration and its identity.
    """
    model = compile_model_source(
        "from cbpf import Box, Parameter\n"
        "length_mm = 250\n"
        "model = Box(length_mm, 27, 4)\n"
        "model.set(length_mm=Parameter('target_length_mm', 50))\n",
        "model.py",
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {
        "length_mm": 250,
        "target_length_mm": 50,
    }
    assert model.parameter_edit_values == ((("length_mm", 50),),)


@pytest.mark.verifies("VER-PARAM-SET-INVALID", id="TEST-PARAM-SET-FOREIGN")
def test_model_set_rejects_foreign_driver(monkeypatch):
    """Given: A pre-existing foreign parameter outside the authored model.
    When: Refer to it indirectly through an external module.
    Then: Reject the out-of-scope declaration instead of adopting it.
    """
    module = ModuleType("cbpf_test_external_parameter")
    module.target = Parameter("target_length_mm", 50)
    monkeypatch.setitem(sys.modules, module.__name__, module)
    with pytest.raises(ForgeError, match="Foreign parameter reference"):
        compile_model_source(
            "from cbpf import Box\n"
            "import cbpf_test_external_parameter as external\n"
            "length_mm = 250\n"
            "model = Box(length_mm, 27, 4)\n"
            "model.set(length_mm=external.target)\n",
            "model.py",
        )


@pytest.mark.verifies("VER-PARAM-SET-SOURCE", id="TEST-PARAM-SET-COMPONENT")
def test_model_set_on_completed_component():
    """Given: A completed component with an editable length.
    When: Set its final length in the model script.
    Then: Retain the component and the original parameter declaration.
    """
    model = compile_model_source(
        "from cbpf import Box, Component\n"
        "length_mm = 250\n"
        "with Component('Rail') as model:\n"
        "    Box(length_mm, 27, 4)\n"
        "model.set(length_mm=50)\n",
        "model.py",
    )
    assert model.objects[0].name == "Rail"
    assert model.parameters[0].evaluate() == 250
    assert model.parameter_edit_values == ((("length_mm", 50),),)


@pytest.mark.verifies("VER-PARAM-SET-SOURCE", id="TEST-PARAM-SET-FACTORY")
def test_model_set_on_decorated_component_root():
    """Given: A class-based reusable root with an automatic input.
    When: Author the root at nominal size and request a final edit.
    Then: Resolve the existing factory input, not a second parameter.
    """
    model = compile_model_source(
        "from cbpf import Box, component\n"
        "@component\n"
        "class Rail:\n"
        "    length_mm = 250\n"
        "    def build(self):\n"
        "        return Box(self.length_mm, 27, 4)\n"
        "model = Rail()\n"
        "model.set(length_mm=50)\n",
        "model.py",
    )
    assert model.objects[0].name == "Rail"
    assert [(p.name, p.evaluate()) for p in model.parameters] == [("length_mm", 250)]
    assert model.parameter_edit_values == ((("length_mm", 50),),)


@pytest.mark.verifies("VER-PARAM-SET-INVALID", id="TEST-PARAM-SET-INVALID")
@pytest.mark.parametrize(
    ("statement", "code"),
    [
        ("model.set()", "INVALID_PARAMETER_EDIT"),
        ("model.set(unknown_mm=50)", "INVALID_PARAMETER_EDIT"),
        ("model.set(derived_mm=50)", "INVALID_PARAMETER_EDIT"),
        ("model.set(length_mm=length_mm + 1)", "INVALID_PARAMETER_EDIT"),
        ("model.set(length_mm=angle_deg)", "PARAMETER_UNIT_MISMATCH"),
        ("model.set(length_mm=True)", "INVALID_SCALAR"),
        (
            "model.set(length_mm=50)\nmodel = model - Box(2, 2, 2)",
            "INVALID_PARAMETER_EDIT",
        ),
    ],
)
def test_invalid_model_set(statement, code):
    """Given: A reachable input and a protected derived parameter.
    When: Author an invalid, cyclic or misplaced edit.
    Then: Compilation fails without invoking a backend.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(
            "from cbpf import Box, Parameter\n"
            "length_mm = 250\n"
            "angle_deg = 30\n"
            "derived_mm = Parameter('derived_mm', length_mm / 10)\n"
            "model = Box(length_mm, derived_mm, 4)\n" + statement,
            "model.py",
        )
    assert caught.value.code == code


@pytest.mark.verifies(
    "VER-PARAM-SET-SWITCH-INVALID", id="TEST-PARAM-SET-SWITCH-INVALID"
)
@pytest.mark.parametrize(
    ("driver", "threshold"),
    [("other_mm", "60"), ("length_mm", "300"), ("length_mm", "True")],
)
def test_invalid_suppression_switch(driver, threshold):
    """Given: A nominal cut and an existing length input.
    When: Author an unrelated input, inactive nominal state or boolean threshold.
    Then: Reject the invalid rule before native execution.
    """
    source = (
        "from cbpf import Box, Cylinder\n"
        "length_mm = 250\n"
        "other_mm = 250\n"
        "body = Box(length_mm, 27, 4)\n"
        "cutter = Cylinder(d=5, h=20)\n"
        "model = body - cutter\n"
        f"model.feature_suppress_when(cutter, {driver}, below={threshold})\n"
        "model.set(length_mm=50)\n"
    )
    with pytest.raises(ForgeError, match="editable|nominal"):
        compile_model_source(source, "model.py")


@pytest.mark.verifies("VER-PARAM-SET-SWITCH-INVALID", id="TEST-PARAM-SET-SWITCH-SOURCE")
@pytest.mark.parametrize(
    ("geometry", "target"),
    [
        ("model = body - cutter", "Cylinder(d=5, h=20)"),
        ("model = body + cutter", "cutter"),
        ("model = body - cutter - Cylinder(d=3, h=20).move(x=10)", "cutter"),
    ],
)
def test_optional_cut_requires_exact_final_application(geometry, target):
    """Given: A nominal stock and a cutter.
    When: Select an unapplied source, join, or nonfinal cut.
    Then: Reject the unsupported operation without executing CAD.
    """
    source = (
        "from cbpf import Box, Cylinder\n"
        "length_mm = 250\n"
        "body = Box(length_mm, 27, 4)\n"
        "cutter = Cylinder(d=5, h=20)\n"
        f"{geometry}\n"
        f"model.feature_suppress_when({target}, length_mm, below=60)\n"
    )
    with pytest.raises(ForgeError):
        compile_model_source(source, "model.py")
