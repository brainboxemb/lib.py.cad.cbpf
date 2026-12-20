"""Two-section Loft intent and native target binding."""

import pytest

from cbpf import Box, Circle2D, ForgeError, Loft, Parameter, Plane, Sketch
from cbpf.backend.solidcraft.commands.loft import LoftCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.loft import LoftIR
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-LOFT-INTENT", id="TEST-LOFT-INTENT")
def test_loft_consumes_both_roots_and_preserves_symbolic_sections():
    height = Parameter("height_mm", 12)
    with collect_roots() as roots:
        with Sketch("Foot") as foot:
            Circle2D(r=8)
        with Sketch("Tip", offset=height) as tip:
            Circle2D(r=4)
        model = Loft([foot, tip], name="Frustum")
        assert list(roots.values()) == [model]
    intent = model.to_ir().geometry
    assert isinstance(intent, LoftIR)
    assert intent.sections == (foot.to_ir(), tip.to_ir())
    ir = ModelIR((model.to_ir(),))
    assert [p.name for p in ir.parameters] == ["height_mm"]
    plan = ShapeTranslator().translate(ir)
    assert len(plan) == 1
    feature = plan[0].section_feature
    assert feature is not None
    assert all(
        actual is expected
        for actual, expected in zip(
            feature.sketch_dependencies(), intent.sections, strict=True
        )
    )
    assert isinstance(plan[0].command, LoftCommand)
    assert feature.bind_sketches(plan[0].command, (1, 2)).to_dict() == {
        "command": "solid.loft",
        "params": {
            "sections": [{"sketch": 1}, {"sketch": 2}],
            "operation": "new",
            "body_name": "Frustum",
        },
    }


@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.verifies("VER-LOFT-APPLIED-PLAN", id="TEST-LOFT-APPLIED-PLAN")
def test_direct_loft_binds_exact_receiver(operation):
    body = Box(40, 40, 10, name="Base")
    with Sketch("Foot") as foot:
        Circle2D(r=8)
    with Sketch("Tip", offset=12) as tip:
        Circle2D(r=4)
    tool = Loft([foot, tip])
    model = body + tool if operation == "join" else body - tool
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert len(plan) == 2
    feature = plan[1].section_feature
    assert feature is not None
    assert all(
        actual is expected
        for actual, expected in zip(
            feature.sketch_dependencies(), tool.to_ir().geometry.sections, strict=True
        )
    )
    assert plan[1].target == 0
    assert isinstance(plan[1].command, LoftCommand)
    assert plan[1].command.operation == operation


@pytest.mark.verifies("VER-LOFT-INVALID", id="TEST-LOFT-INVALID")
def test_loft_rejects_ambiguous_sections():
    with Sketch("Foot") as foot:
        Circle2D(r=8)
    with Sketch("Other plane", plane=Plane.XZ, offset=12) as other:
        Circle2D(r=4)
    with Sketch("Same plane") as same:
        Circle2D(r=4)
    with Sketch("Two regions", offset=12) as ambiguous:
        Circle2D(r=4)
        Circle2D(r=4).move(x=20)
    for sections in (
        [foot],
        [foot, foot],
        [foot, other],
        [foot, same],
        [foot, ambiguous],
    ):
        with pytest.raises(ForgeError):
            Loft(sections)
