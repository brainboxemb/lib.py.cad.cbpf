"""Translate authored body and component material and appearance."""

import pytest

from cbpf import Box, Component, Cylinder, ForgeError, Material
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-PRES-BODY-ORDER", id="TEST-PRES-BODY-ORDER")
def test_presentation_is_immutable_and_order_independent():
    """Compare annotation order and preserve the original body.
    
    Given: A cut body with material and explicit RGB in both orders.
    When: Convert both bodies to IR and translate one to a command plan.
    Then: IR values agree, geometry identity is retained, and the final
          plan carries the normalized appearance and material.
    """
    body = Box(20, 10, 5) - Cylinder(d=4, h=10)
    one = body.with_material(" PETG ", density_g_cm3=1.27, color="#30343b")
    first = one.with_appearance("#b80d0a")
    second = body.with_appearance("#B80D0A").with_material(
        "PETG", density_g_cm3=1.27, color="#30343B"
    )
    assert first.to_ir() == second.to_ir()
    assert first.to_ir().geometry is body.to_ir().geometry
    assert "material" not in body.to_ir().to_dict()
    assert first.to_ir().to_dict()["appearance"] == "#B80D0A"
    plan = ShapeTranslator().translate(ModelIR((first.to_ir(),)))
    assert plan[-1].material == one.to_ir().material
    assert plan[-1].appearance == "#B80D0A"


@pytest.mark.verifies("VER-PRES-FINAL", id="TEST-PRES-FINAL")
def test_presentation_before_boolean_rejected():
    """Reject appearance on a body consumed by a Boolean cut.
    
    Given: An appearance-annotated Box and a cylindrical cutter.
    When: Translate the resulting Boolean body.
    Then: Translation raises ForgeError.
    """
    body = Box(20, 10, 5).with_appearance("#B80D0A") - Cylinder(d=4, h=10)
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((body.to_ir(),)))


@pytest.mark.verifies("VER-PRES-COPY-PLAN", id="TEST-PRES-COPY-PLAN")
def test_copy_source_is_annotated_before_copy():
    """Keep source material and separate copy appearance.
    
    Given: A PETG Box and its moved copy with an explicit RGB color.
    When: Translate the bodies and bind the copy command to Source.
    Then: The source retains material, the move requests a copy, and
          the last plan entry has the copy color.
    """
    source = Box(10, 10, 10, name="Source").with_material("PETG", density_g_cm3=1.27)
    copy = source.copy(name="Copy").move(x=20).with_appearance("#112233")
    plan = ShapeTranslator().translate(ModelIR((source.to_ir(), copy.to_ir())))
    assert plan[0].material == source.to_ir().material
    command = plan[1].bind(["Source"]).to_dict()
    assert command["command"] == "solid.move"
    assert command["params"]["copy"] is True
    assert plan[-1].appearance == "#112233"


@pytest.mark.verifies("VER-PRES-PRECEDENCE-PLAN", id="TEST-PRES-PRECEDENCE-PLAN")
def test_plan_explicit_copy_annotations_and_default_precedence():
    """Resolve component defaults and explicit body annotations.
    
    Given: Five body roots with component defaults, overrides and a copy.
    When: Plan the component and select its root steps.
    Then: The ordered material names and RGB colors match the expected lists.
    """
    petg = Material("PETG", density_g_cm3=1.27, color="#30343B")
    with Component("Part", material=petg, appearance="#202020") as part:
        Box(10, 10, 5, name="Default")
        seed = (
            Box(10, 10, 6, name="Seed")
            .with_material("Aluminum", density_g_cm3=2.7)
            .with_appearance("#112233")
        )
        seed.copy(name="Copy").move(x=20)
        Box(10, 10, 7, name="Color").with_appearance("#FF8000")
        Box(10, 10, 8, name="Metal").with_material("Aluminum", density_g_cm3=2.7)
    owner = part.to_ir()
    commands, roots = ShapeTranslator().plan_model(ModelIR(owner.objects), owner=owner)
    selected = [commands[i] for i in roots]
    assert [step.material.name for step in selected] == [
        "PETG",
        "Aluminum",
        "Aluminum",
        "PETG",
        "Aluminum",
    ]
    assert [step.appearance for step in selected] == [
        "#202020",
        "#112233",
        "#112233",
        "#FF8000",
        "#202020",
    ]


@pytest.mark.verifies("VER-PRES-MULTIBODY-GUARD", id="TEST-PRES-MULTIBODY-GUARD")
def test_multi_body_pattern_defaults_fail_before_execution():
    """Reject a component default on a multi-body pattern root.
    
    Given: A PETG component containing a two-body linear pattern.
    When: Plan the component's objects.
    Then: Planning raises the single-body roots diagnostic.
    """
    with Component("Part", material=Material("PETG", density_g_cm3=1.27)) as part:
        Box(10, 10, 5).linear_pattern(count=2, spacing=20)
    owner = part.to_ir()
    with pytest.raises(ForgeError, match="single-body roots"):
        ShapeTranslator().plan_model(ModelIR(owner.objects), owner=owner)
