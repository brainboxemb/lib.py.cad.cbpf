from dataclasses import FrozenInstanceError

import pytest

from forge import Box
from forge.ir import BoxIR


def test_box_intent() -> None:
    ir = Box(60, 40, 10).to_ir()
    assert ir == BoxIR(60.0, 40.0, 10.0)
    assert all(type(value) is float for value in (ir.length, ir.width, ir.height))
    with pytest.raises(FrozenInstanceError):
        setattr(ir, "length", 12)


@pytest.mark.parametrize("owner", [Box, BoxIR])
@pytest.mark.parametrize("index", [0, 1, 2])
@pytest.mark.parametrize(
    ("bad", "error"),
    [
        (True, TypeError),
        ("10", TypeError),
        (None, TypeError),
        (0, ValueError),
        (-1, ValueError),
        (float("nan"), ValueError),
        (float("inf"), ValueError),
        (10**1000, ValueError),
    ],
)
def test_invalid_dimensions(owner, index, bad, error) -> None:
    dimensions = [1, 2, 3]
    dimensions[index] = bad
    with pytest.raises(error):
        owner(*dimensions)
