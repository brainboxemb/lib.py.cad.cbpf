import pytest

from forge import Box, ForgeError
from forge.frontend.shapes.shape import TranslationShape
from forge.ir import BooleanIR, BoxIR, TranslationIR


@pytest.mark.parametrize("offsets", [(0, 0, 0), (1, -2, 3.5), (-1, 0, -5)])
def test_relative_move_is_immutable(offsets: tuple[float, float, float]) -> None:
    box = Box(10, 10, 5)
    moved = box.move(*offsets)
    assert isinstance(moved, TranslationShape)
    assert moved.to_ir() == TranslationIR(BoxIR(10, 10, 5), *offsets)
    assert box.to_ir() == BoxIR(10, 10, 5)


def test_move_preserves_composition_order() -> None:
    lower = Box(10, 10, 5)
    upper = Box(20, 20, 8)
    stacked = lower | upper.move(z=5)
    expected = BooleanIR(
        lower.to_ir(), TranslationIR(upper.to_ir(), 0, 0, 5)
    )
    assert stacked.to_ir() == expected
    assert stacked.move(x=2).to_ir() == TranslationIR(expected, 2, 0, 0)
    assert upper.move(z=5).move(z=-1).to_ir() == TranslationIR(
        TranslationIR(upper.to_ir(), 0, 0, 5), 0, 0, -1
    )


@pytest.mark.parametrize("value", [float("inf"), float("nan"), True, "2", 10**400])
def test_invalid_move(value) -> None:
    with pytest.raises(ForgeError, match="finite int or float") as caught:
        Box(10, 10, 5).move(z=value)
    assert caught.value.code == "INVALID_TRANSLATION"
    assert caught.value.details["coordinate"] == "z"
