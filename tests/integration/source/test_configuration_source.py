"""Final-model configuration intent without a CAD runtime."""

import pytest

from forge.model_compiler import compile_model_source
from forge.shared.diagnostics import ForgeError

_SOURCE = """
from forge import Box, Parameter, feature, Cylinder
size_mm = Parameter("size_mm", 80)
installed = Parameter("installed", 0, unit="")
body = Box(size_mm, 20, 4 + installed * 2)
cutter = Cylinder(d=5, h=20)
with feature("panel_pin") as pin:
    body = body - cutter
body.configure(active="Medium", columns=(size_mm, installed, pin),
    rows={"Small": (60, 0, True), "Medium": (80, 0, True),
          "Large": (100, 0, False)}, drives={"Installed": (installed, 1)})
"""


@pytest.mark.verifies("VER-CONFIG-SOURCE-INTENT", id="TEST-CONFIG-SOURCE-INTENT")
def test_configuration_preserves_exact_model_intent():
    """Given: A body with editable parameters and one named native cut.
    When: Compile its final-model configuration without any backend.
    Then: Retain ordered typed rows, feature identity and an independent drive.
    """
    model = compile_model_source(_SOURCE, "configured.py")
    assert model.configuration is not None
    assert model.configuration.to_dict() == {
        "active": "Medium",
        "columns": ["parameter:size_mm", "parameter:installed", "feature:panel_pin"],
        "rows": {
            "Small": [60, 0, True],
            "Medium": [80, 0, True],
            "Large": [100, 0, False],
        },
        "drives": [{"name": "Installed", "parameter": "installed", "value": 1}],
    }


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ('active="Medium"', 'active="Missing"'),
        ("(60, 0, True)", "(60, 0, 1)"),
        ("(60, 0, True)", "(60, 0)"),
        ("(60, 0, True)", "60"),
        ("(size_mm, installed, pin)", "(size_mm, size_mm, pin)"),
        ("(installed, 1)", "(Parameter('installed', 0, unit=''), 1)"),
    ],
)
@pytest.mark.verifies("VER-CONFIG-SOURCE-INVALID", id="TEST-CONFIG-SOURCE-INVALID")
def test_configuration_rejects_invalid_intent(old, new):
    """Given: A configuration with one invalid row, column or drive reference.
    When: Compile the model without native execution.
    Then: Reject the invalid configuration explicitly.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(_SOURCE.replace(old, new), "invalid.py")
    assert caught.value.code == "INVALID_CONFIGURATION"


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-DEFINITION",
    id="TEST-CONFIG-SOURCE-DEFINITION",
)
def test_component_configuration_references_definition_not_occurrence():
    """Given: A child definition and a linked occurrence of that definition.
    When: Configure the child feature through its semantic occurrence path.
    Then: Serialize its exact definition path, not a native ID or name guess.
    """
    source = """
from forge import Box, Cylinder, Component, feature, Parameter
size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
"""
    model = compile_model_source(source, "component.py")
    assert model.configuration is not None
    assert model.to_dict()["configuration"]["columns"] == [
        "parameter:size_mm",
        "feature:0/0:panel_pin",
    ]
    duplicate = source.replace(
        "columns=(size_mm, pin)",
        'columns=(size_mm, pin, left.feature("panel_pin"))',
    )
    with pytest.raises(ForgeError) as caught:
        compile_model_source(duplicate, "duplicate.py")
    assert caught.value.code == "INVALID_CONFIGURATION"


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-FINAL-OWNER",
    id="TEST-CONFIG-SOURCE-FINAL-OWNER",
)
def test_configuration_cannot_be_silently_discarded_by_later_geometry():
    """Given: A completed configured final body.
    When: Author additional geometry consuming that configured body.
    Then: Reject the operation rather than dropping the configuration.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(_SOURCE + "\nbody = body.move(x=20)\n", "late.py")
    assert caught.value.code == "INVALID_CONFIGURATION"
