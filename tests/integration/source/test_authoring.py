"""Public model loading and root collection."""

from pathlib import Path

import pytest

from cbpf import Box, ForgeError
from cbpf.forge import Forge


@pytest.mark.parametrize(
    ("source", "count"),
    [
        ("a = Box(1, 2, 3); b = Box(1, 2, 3)", 2),
        ("a = Box(1, 2, 3); b = a.move(x=4)", 1),
        ("a = Box(1, 2, 3); b = Box(2, 3, 4); c = a + b", 1),
        ("a = Box(1, 2, 3); b = a; c = a.move(x=4)", 1),
        ("a = Box(1, 2, 3); b = Box(2, 3, 4).on(a.top)", 2),
        ("Rectangle2D(4, 4).extrude(2)", 1),
        ("(Rectangle2D(4, 4) - Circle2D(d=2)).extrude(2)", 1),
        ("with Sketch() as sketch:\n    Rectangle2D(4, 4)", 1),
        (
            "with Sketch() as sketch:\n    Rectangle2D(4, 4)\nsketch.extrude(2)",
            1,
        ),
        ("Box(1, 2, 3); model = Box(2, 3, 4)", 1),
    ],
)
def test_implicit_roots(tmp_path: Path, source: str, count: int) -> None:
    """Given: A model file with the stated authoring operations.
    When: Load the file through Forge.
    Then: The number of root objects matches the expected count.
    """
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box, Rectangle2D, Circle2D, Sketch\n" + source)
    assert len(Forge().load_file_model(path).objects) == count


def test_collection_resets_on_error(tmp_path: Path) -> None:
    """Given: A model file that creates a box before raising an error.
    When: Load the failing file, then load a new one-box model.
    Then: The first load raises ForgeError and the new model contains one root.
    """
    path = tmp_path / "model.py"
    path.write_text("from cbpf import Box\nBox(1, 2, 3)\nraise RuntimeError()")
    with pytest.raises(ForgeError):
        Forge().load_file_model(path)
    Box(4, 5, 6)
    path.write_text("from cbpf import Box\nBox(1, 2, 3)")
    assert len(Forge().load_file_model(path).objects) == 1
