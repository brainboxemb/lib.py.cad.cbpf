from dataclasses import FrozenInstanceError

import pytest

from forge import Box, ForgeError
from forge.ir import BoxIR


@pytest.mark.verifies("VER-BOX-API-INTENT", id="TEST-BOX-API-INTENT")
def test_box_intent() -> None:
    ir = Box(60, 40, 10).to_ir().geometry
    assert ir == BoxIR(60.0, 40.0, 10.0)
    assert all(type(value) is float for value in (ir.length, ir.width, ir.height))
    with pytest.raises(FrozenInstanceError):
        setattr(ir, "length", 12)


@pytest.mark.parametrize("owner", [Box, BoxIR])
@pytest.mark.parametrize("index", [0, 1, 2])
@pytest.mark.parametrize(
    "bad",
    [
        True,
        "10",
        None,
        0,
        -1,
        float("nan"),
        float("inf"),
        10**1000,
    ],
)
@pytest.mark.verifies("VER-BOX-API-DIMENSIONS", id="TEST-BOX-API-DIMENSIONS")
def test_invalid_dimensions(owner, index, bad) -> None:
    dimensions = [1, 2, 3]
    dimensions[index] = bad
    with pytest.raises(ForgeError) as caught:
        owner(*dimensions)
    assert caught.value.code == "INVALID_DIMENSION"
