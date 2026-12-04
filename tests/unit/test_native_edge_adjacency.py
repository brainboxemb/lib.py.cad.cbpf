"""Native face names may themselves contain history separators."""

from forge.backend.solidcraft.edges import adjacent_faces


def test_nested_face_history_separator():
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
    assert adjacent_faces("a|b|c", {"a", "b|c", "a|b", "c"}) is None
    assert adjacent_faces("a|missing", {"a", "b"}) is None


def test_numbered_wall_hook_history_edge():
    side = "F5:side:l3"
    blend = "F7:blend(F5:side:l1|F5:side:l3)"
    names = {side, blend}
    assert adjacent_faces(f"{side}|{blend}~1", names) == {side, blend}
    assert adjacent_faces(f"{blend}|{side}~12", names) == {side, blend}


def test_genuine_face_suffix_is_not_stripped():
    assert adjacent_faces("a|b~1", {"a", "b~1"}) == {"a", "b~1"}
    assert adjacent_faces("a~2|b~1~3", {"a~2", "b~1"}) == {"a~2", "b~1"}
    assert adjacent_faces("a~1", {"a~1"}) == {"a~1"}
    assert adjacent_faces("a~1", {"a"}) is None


def test_numbered_edge_collision_and_malformed_suffix_fail_closed():
    assert adjacent_faces("a|b~1", {"a", "b", "b~1"}) is None
    assert adjacent_faces("a|b|c~1", {"a", "b|c", "a|b", "c"}) is None
    for suffix in ("~0", "~01", "~-1", "~x", "~", "~١"):
        assert adjacent_faces("a|b" + suffix, {"a", "b"}) is None


def test_numbered_seam_preserves_existing_seam_contract():
    assert adjacent_faces("Cylinder|Cylinder~1", {"Cylinder"}) == {"Cylinder"}
