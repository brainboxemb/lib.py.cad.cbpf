"""Retain the existing explicit experimental adapter preflight evidence."""

import pytest

from cbpf.backend.mitcad.plan import Plan
from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Rectangle2DIR, Shape3DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, JointCutIR, ScaleIR, SplitIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.verifies(
    "VER-SHAPE-JOINT-CUT-UNSUPPORTED-BACKEND", id="TEST-JOINT-CUT-UNSUPPORTED-BACKEND"
)
def test_other_adapter_refuses_neutral_joint_cut():
    """Given: A valid neutral joint operation beyond the Mitcad adapter scope.
    When: Request a Mitcad plan.
    Then: Report an unsupported operation rather than select one receiver.
    """
    depth = ParameterIR("depth_mm", LiteralIR(2), "mm")
    width = ParameterIR("width_mm", LiteralIR(5), "mm")
    left = Shape3DIR(BoxIR(width, 5, 10), position=(2.5, 2.5, 5), name="A")
    right = Shape3DIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B")
    sketch = SketchIR("Cutters", Plane.XY, (Rectangle2DIR(40, 7, (18, 2.5)),))
    tool = Shape3DIR(ExtrudeIR(sketch, depth))
    model = ModelIR((Shape3DIR(JointCutIR((left, right), tool)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as error:
        Plan.from_model(model)
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


@pytest.mark.verifies("VER-SHAPE-SCALE-UNSUPPORTED-BACKEND", id="TEST-SCALE-MITCAD")
def test_scale_is_not_lowered_on_mitcad():
    """Given: A valid neutral scale.
    When: Request a MitCAD plan.
    Then: Refuse without changing the authored geometry.
    """
    model = ModelIR((Shape3DIR(ScaleIR(Shape3DIR(BoxIR(20, 10, 4)), 2)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


@pytest.mark.verifies(
    "VER-SHAPE-PLANE-PARTITION-UNSUPPORTED-BACKEND", id="TEST-SPLIT-MITCAD"
)
def test_partition_is_not_lowered_as_scalar_on_mitcad():
    """Given: A valid neutral partition.
    When: Request a MitCAD plan.
    Then: Refuse without selecting a member.
    """
    model = ModelIR((Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, 6)), Plane.YZ)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


@pytest.mark.verifies(
    "VER-SHAPE-SCALE-COMPOSITION-UNSUPPORTED-BACKEND",
    id="TEST-SCALE-COMPOSITION-MITCAD",
)
def test_scale_chain_refused_by_mitcad():
    """Given: A valid scaled box with a subsequent rigid movement.
    When: Request the other backend.
    Then: Refuse the unsupported scale without changing the model.
    """
    scaled = Shape3DIR(ScaleIR(Shape3DIR(BoxIR(6, 4, 6)), 2))
    moved = Shape3DIR(BodyMoveIR(scaled, (1, 0, 0)))
    model = ModelIR((moved,))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored
