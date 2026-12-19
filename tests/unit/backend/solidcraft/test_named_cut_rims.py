"""Controlled topology selection for named cut rims."""

import pytest

from cbpf.backend.solidcraft.edges import generated_faces, select_operation_edges
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces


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
