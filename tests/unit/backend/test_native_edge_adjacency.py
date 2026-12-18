"""Resolve SolidCraft edge names against exact observed face identities."""

import pytest

from cbpf.backend.solidcraft.edges import (
    adjacent_faces,
    select_operation_edges,
    select_provenance_edges,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges


def test_nested_face_history_separator():
    """Given: A fillet face whose name contains a history separator.
    When: Resolve both orders of the adjacent face names and a repeated seam.
    Then: The observed face identities are preserved without splitting the fillet.
    """
    names = {"End", "Fillet:SideA|SideB", "SideC"}
    assert adjacent_faces("End|Fillet:SideA|SideB", names) == {
        "End",
        "Fillet:SideA|SideB",
    }
    assert adjacent_faces("Fillet:SideA|SideB|End", names) == {
        "End",
        "Fillet:SideA|SideB",
    }
    assert adjacent_faces("SideC|SideC", names) == {"SideC"}


def test_ambiguous_or_unresolved_names_are_not_guessed():
    """Given: A name with two valid splits and a name with an unknown face.
    When: Resolve each against the observed face set.
    Then: Neither ambiguous nor missing identities produce a face pair.
    """
    assert adjacent_faces("a|b|c", {"a", "b|c", "a|b", "c"}) is None
    assert adjacent_faces("a|missing", {"a", "b"}) is None


def test_numbered_wall_hook_history_edge():
    """Given: The observed wall-hook side and blend face names.
    When: Resolve numbered edges in either face order.
    Then: Both edges resolve to the original side and blend identities.
    """
    side = "F5:side:l3"
    blend = "F7:blend(F5:side:l1|F5:side:l3)"
    names = {side, blend}
    assert adjacent_faces(f"{side}|{blend}~1", names) == {side, blend}
    assert adjacent_faces(f"{blend}|{side}~12", names) == {side, blend}


def test_genuine_face_suffix_is_not_stripped():
    """Given: Observed face names that themselves end in a numbered suffix.
    When: Resolve exact faces and a numbered edge containing them.
    Then: Genuine suffixes are retained; an unknown face is not fabricated.
    """
    assert adjacent_faces("a|b~1", {"a", "b~1"}) == {"a", "b~1"}
    assert adjacent_faces("a~2|b~1~3", {"a~2", "b~1"}) == {"a~2", "b~1"}
    assert adjacent_faces("a~1", {"a~1"}) == {"a~1"}
    assert adjacent_faces("a~1", {"a"}) is None


def test_numbered_edge_collision_and_malformed_suffix_fail_closed():
    """Given: Ambiguous face splits and six malformed edge suffixes.
    When: Resolve each candidate against the observed names.
    Then: No ambiguous or malformed name returns a face pair.
    """
    assert adjacent_faces("a|b~1", {"a", "b", "b~1"}) is None
    assert adjacent_faces("a|b|c~1", {"a", "b|c", "a|b", "c"}) is None
    for suffix in ("~0", "~01", "~-1", "~x", "~", "~١"):
        assert adjacent_faces("a|b" + suffix, {"a", "b"}) is None


def test_numbered_seam_preserves_existing_seam_contract():
    """Given: One observed cylindrical face and its repeated seam name.
    When: Resolve the numbered seam edge.
    Then: The result contains exactly the Cylinder face.
    """
    assert adjacent_faces("Cylinder|Cylinder~1", {"Cylinder"}) == {"Cylinder"}


@pytest.mark.parametrize("operation", [False, True])
@pytest.mark.parametrize(
    "extra, message",
    [
        ({"index": 4, "name": "a|b"}, "Invalid native edge index"),
        ({"index": -1, "name": "a|b"}, "Invalid native edge index"),
        ({"index": True, "name": "a|b"}, "Invalid native edge index"),
        ({"index": 5, "name": "a|missing"}, "Unresolved native edge adjacency"),
        ({"index": 5, "name": "a|b|c"}, "Unresolved native edge adjacency"),
        ({"index": 5, "name": None}, "Unresolved native edge adjacency"),
        ({"index": 5, "name": "c"}, None),
    ],
)
def test_provenance_consumers_validate_every_observed_edge(operation, extra, message):
    """Given: A valid selected pair and a second observed edge.
    When: Bind operation or paired face provenance.
    Then: Reject invalid observations even after a match and ignore valid seams.
    """
    faces = [
        {"name": name, "exact": True}
        for name in ("a", "b", "c", "a|b", "b|c", "selected")
    ]
    edges = [{"index": 4, "name": "a|selected"}, extra]

    def select():
        if operation:
            return select_operation_edges(
                Edges.from_operation("cut"), frozenset({"a"}), edges, faces
            )
        return select_provenance_edges(
            frozenset({"a"}), frozenset({"selected"}), edges, faces
        )

    if message is None:
        assert select() == (4,)
    else:
        with pytest.raises(ForgeError, match=message):
            select()
