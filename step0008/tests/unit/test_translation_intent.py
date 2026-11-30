import pytest

from forge import Box, ForgeError
from forge.frontend.shapes.shape import Shape
from forge.ir import BodyMoveIR, BooleanIR, BoxIR, ShapeIR


@pytest.mark.parametrize("offsets", [(0, 0, 0), (1, -2, 3.5), (-1, 0, -5)])
def test_relative_move_is_immutable(offsets) -> None:
    box = Box(10, 10, 5)
    moved = box.move(*offsets)
    assert type(moved) is Shape
    assert moved.to_ir() == ShapeIR(BoxIR(10, 10, 5), offsets)
    assert moved.to_ir().geometry is box.to_ir().geometry
    assert box.to_ir() == ShapeIR(BoxIR(10, 10, 5))


def test_move_preserves_composition_order() -> None:
    lower = Box(10, 10, 5)
    upper = Box(20, 20, 8)
    stacked = lower | upper.move(z=6.5)
    expected = BooleanIR(lower.to_ir(), upper.move(z=6.5).to_ir())
    assert stacked.to_ir() == ShapeIR(expected)
    moved = ShapeIR(BodyMoveIR(ShapeIR(expected), (2, 0, 0)))
    assert stacked.move(x=2).to_ir() == moved
    assert stacked.move(x=2).move(y=4).to_ir() == ShapeIR(
        BodyMoveIR(moved, (0, 4, 0))
    )
    assert stacked.move().to_ir() == stacked.to_ir()
    assert upper.move(z=5).move(z=-1).to_ir() == ShapeIR(BoxIR(20, 20, 8), (0, 0, 4))


@pytest.mark.parametrize("value", [float("inf"), float("nan"), True, "2", 10**400])
def test_invalid_move(value) -> None:
    with pytest.raises(ForgeError, match="finite int or float") as caught:
        Box(10, 10, 5).move(z=value)
    assert caught.value.code == "INVALID_TRANSLATION"
    assert caught.value.details["coordinate"] == "z"
