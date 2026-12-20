"""Frontend translation intent, immutable composition and diagnostics."""

import pytest

from cbpf import Box, ForgeError
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir import BooleanIR, BoxIR, Move3DIR, Shape3DIR


@pytest.mark.parametrize("offsets", [(0, 0, 0), (1, -2, 3.5), (-1, 0, -5)])
def test_relative_move_is_immutable(offsets) -> None:
    """Keep primitive placement independent of its original.

    Given: A centered box and a finite offset.
    When: Create a relative move through the public API.
    Then: The new position is retained without mutating primitive geometry.
    """
    box = Box(10, 10, 5)
    moved = box.move(*offsets)
    assert type(moved) is Shape3D
    if offsets == (0, 0, 0):
        assert moved.to_ir() is box.to_ir()
    else:
        intent = moved.to_ir()
        assert isinstance(intent.geometry, Move3DIR)
        assert intent.geometry.source is box.to_ir()
        assert intent.geometry.offset == offsets
        assert intent.primitive_geometry() is box.to_ir().geometry
    assert moved.to_ir().center_position() == offsets
    assert box.to_ir() == Shape3DIR(BoxIR(10, 10, 5))


def test_move_preserves_composition_order() -> None:
    """Preserve transformation order across Boolean history.

    Given: Two positioned boxes composed into an ordered union.
    When: Move the composite and move a primitive repeatedly.
    Then: IR retains composition order and both individual primitive offsets.
    """
    lower = Box(10, 10, 5)
    upper = Box(20, 20, 8)
    stacked = lower | upper.move(z=6.5)
    expected = BooleanIR(lower.to_ir(), upper.move(z=6.5).to_ir())
    assert stacked.to_ir() == Shape3DIR(expected)
    moved = Shape3DIR(Move3DIR(Shape3DIR(expected), (2, 0, 0)))
    assert stacked.move(x=2).to_ir() == moved
    assert stacked.move(x=2).move(y=4).to_ir() == Shape3DIR(Move3DIR(moved, (0, 4, 0)))
    assert stacked.move().to_ir() == stacked.to_ir()
    first = upper.move(z=5).to_ir()
    second = upper.move(z=5).move(z=-1).to_ir()
    assert second == Shape3DIR(Move3DIR(first, (0, 0, -1)))
    assert second.center_position() == (0, 0, 4)


@pytest.mark.parametrize("value", [float("inf"), float("nan"), True, "2", 10**400])
def test_invalid_move(value) -> None:
    """Reject invalid literal translations.

    Given: A non-finite or nonnumeric Z coordinate.
    When: Request a relative Box move.
    Then: The diagnostic identifies INVALID_TRANSLATION and coordinate z.
    """
    with pytest.raises(ForgeError, match="finite int or float") as caught:
        Box(10, 10, 5).move(z=value)
    assert caught.value.code == "INVALID_TRANSLATION"
    assert caught.value.details["coordinate"] == "z"
