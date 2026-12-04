from pathlib import Path

import pytest

from forge import Box, Circle2D, ForgeError, Rectangle2D, Sketch
from forge.forge import Forge
from forge.ir.sketch import Boolean2DIR, Circle2DIR, ProfileMoveIR, Rectangle2DIR


def test_independent_planar_values_and_operators() -> None:
    rectangle = Rectangle2D(60, 40)
    circle = Circle2D(d=20)
    assert (rectangle - circle).to_ir() == Boolean2DIR(
        "cut", Rectangle2DIR(60, 40), Circle2DIR(20)
    )
    assert (rectangle + circle).to_ir() == (rectangle | circle).to_ir()
    assert (rectangle & circle).to_ir() == Boolean2DIR(
        "intersect", Rectangle2DIR(60, 40), Circle2DIR(20)
    )
    assert rectangle.to_ir() == Rectangle2DIR(60, 40)
    assert circle.to_ir() == Circle2DIR(20)


def test_independent_move_returns_new_value() -> None:
    circle = Circle2D(d=20)
    shifted = circle.move(x=4, y=8)
    assert shifted is not circle
    assert shifted.to_ir() == ProfileMoveIR(Circle2DIR(20), (4, 8))
    assert circle.to_ir() == Circle2DIR(20)


def test_boolean_is_not_contour_collection() -> None:
    with Sketch():
        rectangle = Rectangle2D(60, 40)
        circle = Circle2D(d=20)
        with pytest.raises(ForgeError, match="outside Sketch"):
            rectangle - circle
    assert (rectangle - circle).to_ir() == Boolean2DIR(
        "cut", Rectangle2DIR(60, 40), Circle2DIR(20)
    )


def test_reject_mixed_dimensions() -> None:
    with pytest.raises(ForgeError, match="2D operand"):
        Rectangle2D(60, 40) - Box(10, 10, 10)


def test_load_profile_expression(tmp_path: Path) -> None:
    path = tmp_path / "model.py"
    path.write_text(
        "from forge import Rectangle2D, Circle2D\n"
        "model = Rectangle2D(60, 40) - Circle2D(d=20)\n"
    )
    assert Forge().load_file_model(path).to_dict() == {
        "type": "model",
        "objects": [
            {
                "type": "boolean2d",
                "operation": "cut",
                "left": {
                    "type": "rectangle2d",
                    "length": 60,
                    "width": 40,
                    "position": [0, 0],
                },
                "right": {"type": "circle2d", "diameter": 20, "position": [0, 0]},
            }
        ],
    }
