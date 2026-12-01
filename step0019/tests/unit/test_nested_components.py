from pathlib import Path

import pytest

from forge import Box, Component, ForgeError, component
from forge.forge import Forge


def test_nested_named_decorator_and_lookup():
    with Component("Frame") as frame:

        @component(name="Bracket")
        class Mount:
            def __init__(self, width=20):
                self.width = width

            def build(self):
                Box(self.width, 10, 6)

        left = Mount(name="Left", width=30)
        right = left.copy(name="Right")
        right.move(x=100)
    other = frame.copy(name="Other")
    a = frame.child("Left")
    b = other.child("Left")
    assert a.name == b.name == "Left"
    assert a.path[0] is not b.path[0]
    assert a.path[-1] is b.path[-1]
    assert frame.child("Right").name == "Right"
    assert left.to_ir().name == "Bracket"
    assert left.to_ir().occurrence_name == "Left"
    assert left.to_ir().objects[0].geometry.length == 30


def test_three_levels_and_assembly_only():
    with Component("Machine") as machine:
        with Component("Frame"):
            with Component("Bracket"):
                Box(1, 2, 3)
    assert machine.child("Frame").child("Bracket").name == "Bracket"


def test_duplicate_explicit_labels():
    with pytest.raises(ForgeError, match="Duplicate sibling"):
        with Component("Frame"):
            with Component("Bracket", occurrence_name="Left") as left:
                Box(1, 2, 3)
            left.copy(name="Left")


def test_ambiguous_unnamed_children():
    with Component("Frame") as frame:
        with Component("Bracket") as bracket:
            Box(1, 2, 3)
        bracket.copy()
    with pytest.raises(ForgeError, match="found 2"):
        frame.child("Bracket")


def test_reserved_constructor_name():
    with pytest.raises(ForgeError, match="reserved"):

        @component
        class Part:
            def __init__(self, name):
                self.name = name

            def build(self):
                Box(1, 2, 3)


@pytest.mark.parametrize(
    "tail", ["child.move(x=5)", "child.copy()", "model = child"]
)
def test_escaped_child(tmp_path: Path, tail: str):
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Component\n"
        "with Component('Frame'):\n"
        "    with Component('Child') as child:\n"
        "        Box(1, 2, 3)\n"
        + tail
        + "\n"
    )
    with pytest.raises(ForgeError):
        Forge().load_model(path)
