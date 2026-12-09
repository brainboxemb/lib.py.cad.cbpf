"""Pure authored material and appearance contracts."""

import pytest

from cbpf import Box, Cylinder, ForgeError
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-PRES-BODY-ORDER", id="TEST-PRES-BODY-ORDER")
def test_presentation_is_immutable_and_order_independent():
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
    body = Box(20, 10, 5).with_appearance("#B80D0A") - Cylinder(d=4, h=10)
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((body.to_ir(),)))


@pytest.mark.verifies("VER-PRES-COPY-PLAN", id="TEST-PRES-COPY-PLAN")
def test_copy_source_is_annotated_before_copy():
    source = Box(10, 10, 10, name="Source").with_material("PETG", density_g_cm3=1.27)
    copy = source.copy(name="Copy").move(x=20).with_appearance("#112233")
    plan = ShapeTranslator().translate(ModelIR((source.to_ir(), copy.to_ir())))
    assert plan[0].material == source.to_ir().material
    command = plan[1].bind(["Source"]).to_dict()
    assert command["command"] == "solid.move"
    assert command["params"]["copy"] is True
    assert plan[-1].appearance == "#112233"
