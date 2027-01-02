"""Verify the exact repeated cut face and rim selection."""

import pytest

from cbpf.backend.solidcraft.edges import mirrored_faces, select_operation_edges
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces


def face(name, normal=None, exact=True):
    return {"name": name, "exact": exact, "plane_normal": normal}


@pytest.mark.verifies("VER-REPEATED-RIM-TOPOLOGY", id="TEST-REPEATED-RIM-TOPOLOGY")
@pytest.mark.parametrize("fault", [None, "missing", "foreign", "inexact"])
def test_mirrored_cut_faces(fault):
    """Given: Exact source walls and blind floors before reflection.
    When: Observe the corresponding mirror names or invalid replacements.
    Then: Retain precisely the repeated faces or reject the observation.
    """
    source = frozenset(("F9:side:c1", "F9:bottom#[F9:side:c1]"))
    before = [face(name) for name in source] + [face("F2:top")]
    mirror = [
        face("F9:side:c1@F10.1"),
        face("F9:bottom@F10.1#[F9:side:c1@F10.1]"),
    ]
    after = before + mirror + [face("F2:side:l1#[F9:side:c1@F10.1]")]
    if fault == "missing":
        after.remove(mirror[-1])
    elif fault == "foreign":
        after.append(face("F8:side:c1@F10.1"))
    elif fault == "inexact":
        mirror[0]["exact"] = False
    if fault:
        with pytest.raises(ForgeError):
            mirrored_faces(before, after, 10, source)
    else:
        assert mirrored_faces(before, after, 10, source) == frozenset(
            item["name"] for item in mirror
        )


@pytest.mark.verifies("VER-REPEATED-RIM-TOPOLOGY", id="TEST-REPEATED-RIM-BOUNDARY")
def test_only_adjacent_receiver_caps_exclude_floors_and_unrelated_rims():
    """Given: Two openings, blind floors and an unrelated planar face.
    When: Select original and mirrored entrance rims by cardinal faces.
    Then: Bind only the two entrance edges; retain default strictness.
    """
    faces = [
        face("front", [0, -1, 0]),
        face("rear", [0, 1, 0]),
        face("unrelated", [0, -1, 0]),
        face("F9:side:c1"),
        face("F9:bottom", [0, -1, 0]),
        face("F9:side:c1@F10.1"),
        face("F9:bottom@F10.1", [0, 1, 0]),
    ]
    edges = [
        {"index": i, "name": name}
        for i, name in enumerate(
            (
                "front|F9:side:c1",
                "rear|F9:side:c1@F10.1",
                "F9:side:c1|F9:bottom",
                "F9:side:c1@F10.1|F9:bottom@F10.1",
                "unrelated|front",
            )
        )
    ]
    generated = frozenset(f["name"] for f in faces if f["name"].startswith("F9:"))
    selection = Edges.from_operation(
        "Opening", faces=(Faces.FRONT, Faces.BACK), include_repeated=True
    )
    assert select_operation_edges(selection, generated, edges, faces) == (0, 1)
    original = Edges.from_operation("Opening", faces=(Faces.FRONT,))
    with pytest.raises(ForgeError):
        select_operation_edges(original, generated, edges, faces)


@pytest.mark.verifies("VER-REPEATED-RIM-INTENT", id="TEST-REPEATED-RIM-INTENT")
def test_opt_in_serialization_and_validation():
    """Given: The original named operation selector.
    When: Opt in to repeated rims with and without explicit faces.
    Then: Preserve default serialization and reject incomplete intent.
    """
    original = Edges.from_operation("Opening", faces=(Faces.TOP,))
    assert "include_repeated" not in original.to_dict()
    repeated = Edges.from_operation(
        "Opening", faces=(Faces.TOP,), include_repeated=True
    )
    assert repeated.to_dict()["include_repeated"] is True
    with pytest.raises(ForgeError):
        Edges.from_operation("Opening", include_repeated=True)
