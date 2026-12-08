"""Source-level proof for explicit component profiles and definition identity."""

import json
from pathlib import Path

import pytest

from cbpf import ForgeError
from cbpf.model_compiler import compile_model_source

EXAMPLE = Path(__file__).resolve().parents[3] / "examples/component_properties"
PIN = """
from cbpf import Box, Compensation, ComponentProperties, Material, component, shrink

@component
class Pin:
    diameter_mm = 10
    properties = ComponentProperties()
    def build(self):
        return Box(shrink(self.diameter_mm, self.properties.compensation), 6, 4)
"""


@pytest.mark.verifies("VER-COMPENSATION-PROPERTIES", id="TEST-COMPENSATION-PROPERTIES")
def test_component_property_profile():
    """Given: A documented opted-in component and complete selected profile.
    When: Compile its standalone variant.
    Then: Match exact independently specified geometry, defaults and parameter.
    """
    model = compile_model_source((EXAMPLE / "model.py").read_text(), "model.py")
    assert model.to_dict() == json.loads((EXAMPLE / "expected-ir.yml").read_text())
    assert [(p.name, p.unit) for p in model.parameters] == [("diameter_mm", "mm")]


@pytest.mark.verifies("VER-COMPENSATION-PROPERTIES", id="TEST-PROFILE-IDENTITY")
def test_variant_identity_and_full_replacement():
    """Given: Equivalent and unequal policies and presentation.
    When: Instantiate grouped, chained, changed and cleared variants.
    Then: Only equivalent definitions link; the original stays unchanged.
    """
    model = compile_model_source(
        PIN
        + """
MAT = Material("PETG", density_g_cm3=1.27)
POLICY = Compensation(fixed=0.1)
Grouped = Pin.with_properties(ComponentProperties(
    material=MAT, appearance="Red", compensation=POLICY))
Chained = Pin.with_compensation(POLICY).with_appearance("#ff0000").with_material(MAT)
Grouped.instance()
Chained.instance()
Grouped.with_compensation(Compensation(fixed=0.2)).instance()
Grouped.with_properties(ComponentProperties()).instance()
Pin.instance()
""",
        "identity.py",
    ).to_dict()
    first, linked, different, cleared, original = model["objects"]
    assert first["objects"][0]["geometry"]["length"] == pytest.approx(9.8)
    assert first["material"]["name"] == "PETG"
    assert first["appearance"] == "#FF0000"
    assert linked["type"] == "occurrence" and linked["source"] == 0
    assert different["objects"][0]["geometry"]["length"] == pytest.approx(9.6)
    assert cleared["objects"][0]["geometry"] == {
        "type": "box",
        "length": 10,
        "width": 6,
        "height": 4,
    }
    assert "material" not in cleared and "appearance" not in cleared
    assert original["type"] == "occurrence" and original["source"] == 3
    assert "parameters" not in model


@pytest.mark.parametrize(
    "root",
    [
        "model = Pin.with_compensation(Compensation(fixed=0.1))()",
        "model = Pin.with_compensation(Compensation(fixed=0.1)).instance()",
    ],
)
@pytest.mark.verifies("VER-COMPENSATION-PROPERTIES", id="TEST-PROFILE-ROOT")
def test_direct_variant_root(root):
    """Given: A directly selected compensated component factory.
    When: Compile the root call.
    Then: Publish only the original nominal parameter.
    """
    model = compile_model_source(PIN + root, "root.py")
    assert [(p.name, p.unit) for p in model.parameters] == [("diameter_mm", "mm")]


@pytest.mark.verifies("VER-COMPENSATION-PROPERTIES", id="TEST-PROFILE-LEGACY")
def test_legacy_properties_and_non_opted_in_rejection():
    """Given: An existing class with an ordinary properties field.
    When: Build normally and attempt a nonidentity profile.
    Then: Keep the old field contract and reject unconsumed compensation.
    """
    source = """
from cbpf import Box, Compensation, component
@component
class Legacy:
    properties = 10
    def build(self):
        return Box(self.properties, 6, 4)
"""
    model = compile_model_source(source + "model = Legacy()", "legacy.py")
    assert [p.name for p in model.parameters] == ["properties"]
    with pytest.raises(ForgeError, match="Declare properties"):
        compile_model_source(
            source + "Legacy.with_compensation(Compensation(fixed=0.1))()",
            "legacy.py",
        )


@pytest.mark.verifies("VER-COMPENSATION-PROPERTIES", id="TEST-PROFILE-CHILD")
def test_child_does_not_inherit():
    """Given: An opted-in parent and independently opted-in child.
    When: Apply a profile only to the parent.
    Then: The child's dimensions remain unchanged.
    """
    model = compile_model_source(
        PIN
        + """
@component
class Parent:
    properties = ComponentProperties()
    def build(self):
        Pin()
Parent.with_compensation(Compensation(fixed=0.1))()
""",
        "nested.py",
    ).to_dict()
    child = model["objects"][0]["objects"][0]
    assert child["objects"][0]["geometry"]["length"] == 10
