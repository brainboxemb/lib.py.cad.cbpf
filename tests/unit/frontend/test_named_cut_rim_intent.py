"""Reject unavailable named cut rims without modifying authored roots."""

import pytest

from cbpf import Box, Edges, Faces, ForgeError, Sketch, SlotCenterToCenter2D, feature
from cbpf.frontend.authoring import collect_component, collect_roots


def _slot(board, name="Slot", *, suppressed=False, y=15):
    with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
        SlotCenterToCenter2D((20, y), (40, y), 8)
    tool = slot.extrude(through_all=True)
    with feature(name, suppressed=suppressed):
        return board - tool


@pytest.mark.parametrize("case", ["missing", "suppressed", "duplicate", "copied"])
@pytest.mark.verifies("VER-CUT-RIM-INVALID", id="TEST-CUT-RIM-INVALID")
def test_cut_rim_rejects_unavailable_name(case):
    """Given: An unavailable or ambiguous named cut.
    When: Request the same semantic top-rim selector.
    Then: Reject instead of selecting other upper edges.
    """
    with collect_roots() as roots:
        cut = _slot(Box(120, 80, 10), suppressed=case == "suppressed")
        receiver = (
            _slot(cut, y=-15)
            if case == "duplicate"
            else cut.copy()
            if case == "copied"
            else cut
        )
        name = "Missing" if case == "missing" else "Slot"
        before = tuple(roots.values())
        with pytest.raises(ForgeError) as caught:
            receiver.chamfer(0.5, edges=Edges.from_operation(name, faces=(Faces.TOP,)))
        assert caught.value.code == "INVALID_OPERATION_REFERENCE"
        assert tuple(roots.values()) == before


def test_foreign_cut_name_does_not_enter_local_receiver():
    """Given: A named cut in another component.
    When: Select that name on an unrelated local plate.
    Then: Reject the unavailable name without registering a modifier.
    """
    with collect_roots():
        with collect_component():
            _slot(Box(120, 80, 10))
        with collect_component() as roots:
            local = Box(120, 80, 10)
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                local.chamfer(
                    0.5, edges=Edges.from_operation("Slot", faces=(Faces.TOP,))
                )
            assert caught.value.code == "INVALID_OPERATION_REFERENCE"
            assert tuple(roots.values()) == before
