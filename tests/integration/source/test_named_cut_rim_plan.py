"""Verify public named cut rim intent lowers to the exact command."""

import pytest

from cbpf import (
    Box,
    Circle2D,
    Direction,
    Edges,
    Faces,
    Hole,
    Plane,
    Rectangle2D,
    Sketch,
    SlotCenterToCenter2D,
    feature,
)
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


@pytest.mark.parametrize("historical", [False, True])
def test_mirrored_cut_rim_binds_original_and_mirror(historical):
    """Given: A named cut on a face or an associative historical cap.
    When: Mirror that cut and select its two entrance directions.
    Then: Plan the same exact cut and mirror provenance for both supports.
    """
    if historical:
        base = Rectangle2D(100, 80).extrude(20, dir=Direction.BOTH)
        support = base.top
    else:
        base = Box(100, 80, 20)
        support = base.face(Faces.TOP)
    with Sketch("Profiles", plane=support) as marks:
        Circle2D(d=8).move(12, 12)
    tool = marks.extrude(3, dir=Direction.NEGATIVE)
    with feature("Marks"):
        cut = base - tool
    body = cut.mirror(Plane.XY, source=tool)
    result = body.fillet(
        0.5,
        edges=Edges.from_operation(
            "Marks", faces=(Faces.TOP, Faces.BOTTOM), include_repeated=True
        ),
    )
    plan = ShapeTranslator().translate_shape(result.to_ir())
    (origin,) = plan[-1].operation_sources
    ((mirror,),) = plan[-1].operation_repeats
    assert plan[origin].named_feature == "Marks"
    assert plan[origin].command.operation == "cut"
    assert plan[mirror].command.feature_sources == (origin,)
