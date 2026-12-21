"""Verify public named cut rim intent lowers to the exact command."""

import pytest

from cbpf import Box, Edges, Faces, Hole, Sketch, SlotCenterToCenter2D, feature
from cbpf.backend.solidcraft.translators import ShapeTranslator


def _slot(board, name="Slot", *, suppressed=False, y=15):
    with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
        SlotCenterToCenter2D((20, y), (40, y), 8)
    tool = slot.extrude(through_all=True)
    with feature(name, suppressed=suppressed):
        return board - tool


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.parametrize("later_hole", [False, True])
@pytest.mark.verifies("VER-CUT-RIM-PLAN", id="TEST-CUT-RIM-PLAN")
def test_named_cut_rim_binds_exact_operation(modifier, later_hole):
    """Given: A named face-attached slot cut and an unrelated bore.
    When: Select its top rim, including after a later cut.
    Then: Preserve the neutral name and bind only the exact cut command.
    """
    board = Box(120, 80, 10)
    if not later_hole:
        board = board + Hole(d=5).on(board.top, x=-30)
    cut = _slot(board)
    receiver = cut + Hole(d=5).on(cut.top, x=-30) if later_hole else cut
    selector = Edges.from_operation("Slot", faces=(Faces.TOP,))
    result = getattr(receiver, modifier)(0.5, edges=selector).to_ir()
    assert result.geometry.edges == selector
    assert result.geometry.source is receiver.to_ir()
    assert cut.to_ir().feature_name == "Slot"
    plan = ShapeTranslator().translate_shape(result)
    index = 1 if later_hole else 2
    assert plan[-1].operation_sources == (index,)
    assert plan[index].named_feature == "Slot"
    assert plan[index].command.operation == "cut"
    assert plan[index].target is not None
    assert plan[index].tool is None
