"""Component presentation and SolidCraft command translation."""

import pytest

from cbpf import Box, Component, ForgeError, Material
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-PRES-PRECEDENCE-PLAN", id="TEST-PRES-PRECEDENCE-PLAN")
def test_plan_explicit_copy_annotations_and_default_precedence():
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
    with Component("Part", material=Material("PETG", density_g_cm3=1.27)) as part:
        Box(10, 10, 5).linear_pattern(count=2, spacing=20)
    owner = part.to_ir()
    with pytest.raises(ForgeError, match="single-body roots"):
        ShapeTranslator().plan_model(ModelIR(owner.objects), owner=owner)
