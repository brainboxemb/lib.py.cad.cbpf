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
