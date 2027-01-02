"""Check end-rim selection of a named sketch join."""

import pytest

from cbpf.backend.solidcraft.edges import select_operation_edges
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces


@pytest.mark.verifies("VER-JOINED-RIM-TOPOLOGY", id="TEST-JOINED-RIM-TOPOLOGY")
@pytest.mark.parametrize("fault", [None, "missing", "inexact", "wrong_direction"])
def test_joined_cap_edges(fault):
    """Given: Two generated cap pieces, two sides and a receiver.
    When: Resolve the selected cap direction on current topology.
    Then: Pick only the cap/side edges or reject incomplete evidence.
    """
    names = (
        "F4:top#[F4:side:c1]",
        "F4:top#[F4:side:c2]",
        "F4:side:c1",
        "F4:side:c2",
    )
    faces = [
        {"name": name, "exact": True, "plane_normal": [0, 0, 1] if i < 2 else None}
        for i, name in enumerate(names)
    ]
    faces.append({"name": "F2:top", "exact": True, "plane_normal": [0, 0, 1]})
    edges = [
        {"index": i, "name": name}
        for i, name in enumerate(
            (
                f"{names[0]}|{names[2]}",
                f"{names[1]}|{names[3]}",
                f"F2:top|{names[2]}",
                f"F2:top|{names[3]}",
            )
        )
    ]
    direction = Faces.TOP
    if fault == "missing":
        edges.pop(1)
    elif fault == "inexact":
        faces[1]["exact"] = False
    elif fault == "wrong_direction":
        direction = Faces.FRONT
    selection = Edges.from_operation("Ribs", faces=(direction,))
    if fault:
        with pytest.raises(ForgeError):
            select_operation_edges(
                selection, frozenset(names), edges, faces, joined_extrusion=True
            )
    else:
        assert select_operation_edges(
            selection, frozenset(names), edges, faces, joined_extrusion=True
        ) == (0, 1)
