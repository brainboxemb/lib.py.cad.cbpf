"""Test-first semantic cut-rim contract (Change 0411)."""

import pytest

from cbpf import (
    Box,
    Edges,
    Faces,
    ForgeError,
    Hole,
    Sketch,
    SlotCenterToCenter2D,
    feature,
)
from cbpf.backend.solidcraft.edges import generated_faces, select_operation_edges
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.frontend.authoring import collect_component, collect_roots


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


def _observed_topology():
    before = [
        {"name": "top", "exact": True, "plane_normal": [0, 0, 1]},
        {"name": "bottom", "exact": True, "plane_normal": [0, 0, -1]},
        {"name": "outer", "exact": True, "plane_normal": [1, 0, 0]},
        {"name": "bore", "exact": True, "plane_normal": None},
    ]
    walls = [f"F17:wall{i}" for i in range(4)]
    after = before + [
        {"name": name, "exact": True, "plane_normal": None} for name in walls
    ]
    edges = (
        [{"index": i, "name": f"{name}|top"} for i, name in enumerate(walls, 10)]
        + [{"index": i, "name": f"{name}|bottom"} for i, name in enumerate(walls, 20)]
        + [
            {"index": 30, "name": "bore|top"},
            {"index": 31, "name": "outer|top"},
            {"index": 32, "name": f"{walls[0]}|{walls[1]}"},
        ]
    )
    return before, after, edges


@pytest.mark.parametrize("fault", [None, "stale", "ambiguous", "inexact"])
@pytest.mark.verifies("VER-CUT-RIM-TOPOLOGY", id="TEST-CUT-RIM-TOPOLOGY")
def test_slot_topology_selects_four_exact_upper_edges(fault):
    """Given: Four generated slot walls, a bore and outer faces.
    When: Select only their top adjacency.
    Then: Return exactly four upper edges, or reject bad provenance.
    """
    before, after, edges = _observed_topology()
    generated = generated_faces(before, after, 17)
    assert generated == frozenset(f"F17:wall{i}" for i in range(4))
    if fault == "stale":
        after.pop()
    elif fault == "ambiguous":
        after.append({"name": "other", "exact": True, "plane_normal": [0, 0, 1]})
    elif fault == "inexact":
        after[-1] = {**after[-1], "exact": False}
    selector = Edges.from_operation("Slot", faces=(Faces.TOP,))
    if fault is None:
        assert select_operation_edges(selector, generated, edges, after) == (
            10,
            11,
            12,
            13,
        )
    else:
        with pytest.raises(ForgeError):
            select_operation_edges(selector, generated, edges, after)
