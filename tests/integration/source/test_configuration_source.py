"""Final-model configuration intent without a CAD runtime."""

import json
from pathlib import Path

import pytest

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir.configuration import ConfigurationIR
from cbpf.ir.parameter import ParameterIR
from cbpf.shared.diagnostics import ForgeError

_SOURCE = """
from cbpf import Box, Parameter, feature, Cylinder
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
from cbpf import Box, Cylinder, Component, feature, Parameter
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


@pytest.mark.parametrize("initial", [120, 50])
@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-SHEET-PRE-FOLD-SWITCH",
    id="TEST-CONFIG-SOURCE-SHEET-PRE-FOLD-SWITCH",
)
def test_sheet_switch_propagates_through_linked_component(initial):
    """Given: A finished sheet with a pre-fold optional cut inside a component.
    When: Compile the linked component assembly with an automatic switch.
    Then: Preserve the exact cut path and one editable input on the document.
    """
    source = """
from cbpf import Assembly, Component, Circle2D, Rectangle2D, Sketch, Parameter
depth_mm = Parameter("depth_mm", 120)
with Assembly("Fixture") as model:
    with Component("Rail") as rail:
        with Sketch("Blank") as blank:
            Rectangle2D(80, depth_mm)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Optional", offset=2) as openings:
            Circle2D(d=4).move(x=-15, y=35)
        tool = openings.extrude(-4)
        sheet = sheet - tool
        sheet = sheet.fold(line=((20, -60), (20, 60)), fixed=(-30, 0, 0))
        sheet.feature_suppress_when(tool, depth_mm, below=100)
    rail.copy(name="Linked").at(x=100)
"""
    source = source.replace(
        'Parameter("depth_mm", 120)', f'Parameter("depth_mm", {initial})'
    )
    model = compile_model_source(source, "sheet_switch.py")
    assert [parameter.name for parameter in model.parameters] == ["depth_mm"]
    config = model.to_dict()["configuration"]
    assert config["rows"]["Default"] == [initial, initial < 100]
    assert config["columns"] == ["parameter:depth_mm", "feature:@sheet:0/0/0:1"]
    assert config["switches"] == [
        {
            "feature": "feature:@sheet:0/0/0:1",
            "parameter": "depth_mm",
            "below": 100,
        }
    ]


_INDEPENDENT_SHEET_SOURCE = """
from cbpf import Assembly, Circle2D, Rectangle2D, Sketch, Parameter, component

@component
class Rail:
    depth_mm = 120

    def build(self):
        with Sketch("Blank") as blank:
            Rectangle2D(80, self.depth_mm)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Optional", offset=2) as openings:
            Circle2D(d=4).move(x=-15, y=35)
        tool = openings.extrude(-4)
        sheet = sheet - tool
        with Sketch("Fold line") as sketch:
            line = sketch.line(
                start=(20, -self.depth_mm / 2),
                end=(20, self.depth_mm / 2),
            )
        sheet = sheet.fold(line=line, angle=90, fixed=(-30, 0, 0))
        return sheet.feature_suppress_when(tool, self.depth_mm, below=100)

long_mm = Parameter("long_mm", 120)
short_mm = Parameter("short_mm", 50)
with Assembly("Fixture") as model:
    Rail.instance(name="Long", depth_mm=long_mm)
    Rail.instance(name="Linked", depth_mm=long_mm).at(x=100)
    Rail.instance(name="Short", depth_mm=short_mm).at(x=200)
    Rail.instance(name="Fixed", depth_mm=FIXED_VALUE).at(x=300)
"""


@pytest.mark.parametrize("fixed", [50, 100, 120])
@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
)
def test_independent_sheet_switches_from_reusable_arguments(fixed):
    """Given: Two editable rail definitions, a linked copy and one fixed rail.
    When: Compile one reusable sheet component for all argument bindings.
    Then: Preserve unique targets and exact drivers without adding parameters.
    """
    source = _INDEPENDENT_SHEET_SOURCE.replace("FIXED_VALUE", str(fixed))
    model = compile_model_source(source, "independent_switches.py")
    assert {parameter.name for parameter in model.parameters} == {
        "long_mm",
        "short_mm",
    }
    config = model.configuration
    assert config is not None
    assert len(config.switches) == 3
    assert [switch.initially_suppressed for switch in config.switches] == [
        False,
        True,
        fixed < 100,
    ]
    assert len({id(switch.feature) for switch in config.switches}) == 3
    serialized = config.to_dict(model.objects)
    assert serialized["rows"] == {"Default": [120, False, 50, True]}
    assert serialized["columns"][::2] == [
        "parameter:long_mm",
        "parameter:short_mm",
    ]
    switches = serialized["switches"]
    assert [switch.get("parameter") for switch in switches] == [
        "long_mm",
        "short_mm",
        None,
    ]
    assert switches[2]["value"] == fixed
    assert len({switch["feature"] for switch in switches}) == 3


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-FIXED-SHEET-SWITCHES",
)
def test_fixed_sheet_switches_have_no_editable_configuration_columns():
    """Given: Reusable sheet definitions driven by literal arguments only.
    When: Compile short, threshold-equal and long definitions.
    Then: Keep exact feature intents without any artificial input columns.
    """
    source = (
        _INDEPENDENT_SHEET_SOURCE.replace("depth_mm=long_mm", "depth_mm=120")
        .replace("depth_mm=short_mm", "depth_mm=50")
        .replace("FIXED_VALUE", "100")
    )
    model = compile_model_source(source, "fixed_switches.py")
    assert model.parameters == ()
    config = model.configuration
    assert config is not None
    assert config.columns == ()
    assert [switch.initially_suppressed for switch in config.switches] == [
        False,
        True,
        False,
    ]


@pytest.mark.parametrize("value", ["True", "float('inf')", "float('nan')"])
@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INVALID-SHEET-SWITCH",
    id="TEST-CONFIG-SOURCE-INVALID-FIXED-SHEET-SWITCH",
)
def test_invalid_fixed_sheet_switch_driver(value):
    """Given: Valid sheet geometry but an invalid conditional driver.
    When: Author the automatic cut switch.
    Then: Reject bool and nonfinite values instead of adding a rule.
    """
    source = _INDEPENDENT_SHEET_SOURCE.replace(
        "self.depth_mm, below=100", f"{value}, below=100"
    ).replace("FIXED_VALUE", "120")
    with pytest.raises(ForgeError) as caught:
        compile_model_source(source, "invalid_fixed_switch.py")
    assert caught.value.code == "INVALID_CONFIGURATION"


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-SHARED-SHEET-DRIVER",
)
def test_independent_sheet_definitions_can_share_one_editable_driver():
    """Given: Two independent definitions using the same editable declaration.
    When: Compile one nominal automatic configuration.
    Then: Keep two target columns but only one exact parameter column.
    """
    source = _INDEPENDENT_SHEET_SOURCE.replace(
        'Rail.instance(name="Short", depth_mm=short_mm)',
        'Rail(name="Short", depth_mm=long_mm)',
    ).replace("FIXED_VALUE", "100")
    model = compile_model_source(source, "shared_switch_driver.py")
    assert [parameter.name for parameter in model.parameters] == ["long_mm"]
    config = model.configuration
    assert config is not None
    assert len(config.switches) == 3
    assert config.switches[0].parameter is config.switches[1].parameter
    assert config.switches[0].feature is not config.switches[1].feature
    assert len(config.columns) == 3
    assert config.rows == (("Default", (120, False, False)),)


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INVALID-SHEET-SWITCH",
    id="TEST-CONFIG-SOURCE-DUPLICATE-SHEET-SWITCH",
)
def test_duplicate_automatic_sheet_target_is_rejected():
    """Given: A compiled sheet target already has an automatic driver.
    When: Try to add the same exact target twice.
    Then: Reject the conflict before native execution.
    """
    model = compile_model_source(
        _INDEPENDENT_SHEET_SOURCE.replace("FIXED_VALUE", "100"),
        "duplicate_switch.py",
    )
    config = model.configuration
    assert config is not None
    with pytest.raises(ForgeError, match="unique active nominal cut"):
        ConfigurationIR.automatic((*config.switches, config.switches[0]))


@pytest.mark.parametrize(
    ("declarations", "driver", "expected"),
    [
        ("FIXED_MM = 50", "FIXED_MM", 50),
        ("FIXED_MM = 100", "FIXED_MM", 100),
        ("FIXED_MM = 120", "FIXED_MM", 120),
        ("FIXED_CM = 10", "FIXED_CM", 100),
        ("DEPTH_MM = 555\nPROFILE_MM = 18", "DEPTH_MM - 2 * PROFILE_MM", 519),
        ("DEPTH_CM = 12\nPROFILE_MM = 10", "DEPTH_CM - 2 * PROFILE_MM", 100),
    ],
)
@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SOURCE-FIXED-EXPRESSIONS",
)
def test_fixed_expression_arguments_preserve_switch_intent(
    declarations, driver, expected
):
    """Given: Reusable sheet geometry with mixed fixed and editable arguments.
    When: Compile length constants and arithmetic at the actual entrypoint.
    Then: Preserve canonical length, exact target identity and editable inputs.
    """
    source = (
        declarations + "\n" + _INDEPENDENT_SHEET_SOURCE.replace("FIXED_VALUE", driver)
    )
    model = compile_model_source(source, "fixed_expression_switches.py")
    assert {parameter.name for parameter in model.parameters} == {
        "long_mm",
        "short_mm",
    }
    config = model.configuration
    assert config is not None
    assert [switch.initially_suppressed for switch in config.switches] == [
        False,
        True,
        expected < 100,
    ]
    switches = config.to_dict(model.objects)["switches"]
    assert switches[2]["value"] == expected
    assert len({switch["feature"] for switch in switches}) == 3
    assert config.rows == (("Default", (120, False, 50, True)),)


@pytest.mark.parametrize(
    ("declarations", "driver"),
    [
        ("FIXED_DEG = 50", "FIXED_DEG"),
        ("LENGTH_MM = 100\nWIDTH_MM = 2", "LENGTH_MM / WIDTH_MM"),
        ("LENGTH_MM = 100", "LENGTH_MM / 0"),
        ("LENGTH_MM = 100", "LENGTH_MM * 1e308"),
        ("", "self.depth_mm + 1"),
        ("", 'Parameter("derived_mm", self.depth_mm + 1)'),
    ],
)
@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-INVALID-SHEET-SWITCH",
    id="TEST-CONFIG-SOURCE-INVALID-EXPRESSION-SHEET-SWITCH",
)
def test_invalid_expression_sheet_switch_driver(declarations, driver):
    """Given: A valid sheet cut with an incompatible or dependent driver.
    When: Author the automatic cut switch.
    Then: Reject it rather than freeze a dependency or create a native rule.
    """
    source = (
        declarations
        + "\n"
        + _INDEPENDENT_SHEET_SOURCE.replace(
            "self.depth_mm, below=100", f"{driver}, below=100"
        ).replace("FIXED_VALUE", "120")
    )
    with pytest.raises(ForgeError) as caught:
        compile_model_source(source, "invalid_expression_switch.py")
    assert caught.value.code == "INVALID_CONFIGURATION"


def test_editable_sheet_switch_threshold_retains_display_unit():
    """Given: An editable cm input and equivalent canonical length.
    When: Compile its automatic switch at a 10 cm threshold.
    Then: Preserve the exact declaration and display-unit comparison.
    """
    source = (
        _INDEPENDENT_SHEET_SOURCE.replace(
            'Parameter("long_mm", 120)', 'Parameter("long_mm", 10, unit="cm")'
        )
        .replace("below=100", "below=10")
        .replace("FIXED_VALUE", "120")
    )
    model = compile_model_source(source, "editable_display_unit.py")
    config = model.configuration
    assert config is not None
    driver = config.switches[0].parameter
    assert isinstance(driver, ParameterIR)
    assert driver.name == "long_mm"
    assert driver.unit == "cm"
    assert driver.evaluate() == 100
    assert config.switches[0].nominal_value == 10
    assert not config.switches[0].initially_suppressed


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-COMPONENT-BOX", id="TEST-CONFIG-SOURCE-COMPONENT-BOX"
)
def test_independent_box_creation_columns():
    """Given: Independent Box definitions sharing a local feature label.
    When: Compile the display configuration.
    Then: Preserve distinct targets and exact saved rows.
    """
    folder = Path(__file__).resolve().parents[3] / "examples"
    folder = folder / "configuration_optional_components"
    source = (folder / "model.py").read_text()
    model = compile_model_source(source, "optional_components.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    assert model.configuration is not None
    front, rear = model.configuration.columns
    assert front is not rear


@pytest.mark.verifies(
    "VER-CONFIG-SOURCE-COMPONENT-BOX", id="TEST-CONFIG-SOURCE-INVALID-COMPONENT-BOX"
)
@pytest.mark.parametrize(
    ("source", "code"),
    [
        (
            'with feature("Body") as box:\n    model = Box(80, 2, 50)\n'
            'model.configure(active="Off", columns=(box,), rows={"Off": (True,)})',
            "INVALID_CONFIGURATION",
        ),
        (
            'with Component("Part") as model:\n'
            '    with feature("Body") as box:\n        body = Box(80, 2, 50)\n'
            "    body - Box(4, 4, 4)\n"
            'model.configure(active="Off", columns=(box,), rows={"Off": (True,)})',
            "INVALID_CONFIGURATION",
        ),
        (
            'with feature("Body", suppressed=True):\n    model = Box(80, 2, 50)',
            "INVALID_FEATURE",
        ),
    ],
)
def test_creation_feature_rejects_unqualified_targets(source, code):
    """Given: A Box outside the qualified direct component scope.
    When: Configure it or request initial suppression.
    Then: Reject unsupported behavior before native execution.
    """
    with pytest.raises(ForgeError) as caught:
        compile_model_source(
            "from cbpf import Box, Component, feature\n" + source, "invalid_box.py"
        )
    assert caught.value.code == code
