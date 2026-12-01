from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.forge import Forge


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
            "with Sketch() as sketch:\n    Rectangle2D(4, 4)\n"
            "sketch.extrude(2)",
            1,
        ),
        ("Box(1, 2, 3); model = Box(2, 3, 4)", 1),
    ],
)
def test_implicit_roots(tmp_path: Path, source: str, count: int) -> None:
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Box, Rectangle2D, Circle2D, Sketch\n" + source
    )
    assert len(Forge().load_model(path).objects) == count


def test_collection_resets_on_error(tmp_path: Path) -> None:
    path = tmp_path / "model.py"
    path.write_text("from forge import Box\nBox(1, 2, 3)\nraise RuntimeError()")
    with pytest.raises(ForgeError):
        Forge().load_model(path)
    Box(4, 5, 6)
    path.write_text("from forge import Box\nBox(1, 2, 3)")
    assert len(Forge().load_model(path).objects) == 1
