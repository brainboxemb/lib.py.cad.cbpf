"""Component material and appearance declarations and identity."""

import pytest

from cbpf import Box, Component, ForgeError, Material, Parameter, component
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-PRES-CONTEXT", id="TEST-PRES-CONTEXT")
def test_context_and_fluent_defaults_match():
    """Given: Two equivalent components with the same material and appearance.
    When: Author defaults in the context or apply them after completion.
    Then: The neutral representations agree without introducing parameters.
    """
    material = Material(" PETG ", density_g_cm3=1.27, color="#30343b")
    with Component("Part", material=material, appearance="#112233") as first:
        Box(10, 10, 5)
    with Component("Part") as second:
        Box(10, 10, 5)
    assert second.with_appearance("#112233").with_material(material) is second
    assert first.to_ir() == second.to_ir()
    assert first.to_ir().material is material
    assert first.to_ir().appearance == "#112233"
    assert not ModelIR((first.to_ir(),)).parameters


@pytest.mark.verifies("VER-PRES-FACTORY", id="TEST-PRES-FACTORY")
def test_existing_factory_fields_not_intercepted():
    """Given: A component constructor accepting material and appearance arguments.
    When: Use the arguments to annotate its box.
    Then: The body receives the annotations without setting a component default.
    """

    @component
    class Part:
        def __init__(self, material=None, appearance=None):
            self.material = material
            self.appearance = appearance

        def build(self):
            return (
                Box(10, 10, 5)
                .with_material(self.material, density_g_cm3=1.27)
                .with_appearance(self.appearance)
            )

    part = Part(material="PETG", appearance="#112233")
    body = part.to_ir().objects[0]
    assert body.material.name == "PETG"
    assert body.appearance == "#112233"
    assert part.to_ir().material is None


@pytest.mark.parametrize("action", ["copy", "move", "to_ir", "child", "feature"])
@pytest.mark.verifies("VER-PRES-EXPOSURE", id="TEST-PRES-EXPOSURE")
def test_assignment_after_exposure_rejected(action):
    """Given: A completed component and one of five exposure operations.
    When: Attempt to change appearance after exposing the component.
    Then: Reject the change and preserve the existing neutral representation.
    """
    with collect_roots():
        with Component("Part") as part:
            Box(10, 10, 5)
            with Component("Nested"):
                Box(1, 1, 1)
        if action in {"child", "feature"}:
            try:
                getattr(part, action)("Nested")
            except ForgeError:
                pass
        elif action == "move":
            part.move(x=10)
        else:
            getattr(part, action)()
        intent = part.to_ir()
        with pytest.raises(ForgeError, match="before exposing"):
            part.with_appearance("#112233")
        assert part.to_ir() is intent


@pytest.mark.verifies("VER-PRES-LINK-INTENT", id="TEST-PRES-LINK-INTENT")
def test_frozen_child_and_linked_definition_identity():
    """Given: A child component with a material and a linked copy.
    When: Inspect the parent and try to change the exposed child.
    Then: The copy shares the exact definition and the later change is rejected.
    """
    material = Material("PETG", density_g_cm3=1.27)
    with Component("Parent") as parent:
        with Component("Part") as part:
            Box(10, 10, 5)
        part.with_material(material)
        copy = part.copy()
    definition = parent.to_ir().objects[0]
    assert copy.to_ir().source is definition
    assert definition.material is material
    with pytest.raises(ForgeError, match="before exposing"):
        part.with_material(material)


@pytest.mark.verifies("VER-PRES-INVALID-COMPONENT", id="TEST-PRES-INVALID-COMPONENT")
def test_invalid_component_defaults_rejected():
    """Given: An invalid material argument, color and zero material density.
    When: Construct the component or material.
    Then: Each invalid declaration raises ForgeError.
    """
    with pytest.raises(ForgeError):
        Component("Part", material="PETG")
    with pytest.raises(ForgeError):
        Component("Part", appearance="orange")
    with pytest.raises(ForgeError):
        Material("PETG", density_g_cm3=0)


@pytest.mark.verifies("VER-PRES-CONFIG-SEAL", id="TEST-PRES-CONFIG-SEAL")
def test_configuration_seals_component_defaults():
    """Given: A component with a material and editable height.
    When: Attach a configuration and then attempt to change its appearance.
    Then: Reject the change after the component has been exposed.
    """
    height = Parameter("height_mm", 5)
    with collect_roots():
        with Component("Part") as part:
            Box(10, 10, height)
        part.with_material(Material("PETG", density_g_cm3=1.27))
        part.configure(active="A", columns=(height,), rows={"A": (5,)})
        with pytest.raises(ForgeError, match="before exposing"):
            part.with_appearance("#112233")
