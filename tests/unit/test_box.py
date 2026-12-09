"""Box construction, immutable geometry and dimension validation without CAD."""

from dataclasses import FrozenInstanceError

import pytest

from cbpf import Box, ForgeError, Parameter
from cbpf.ir import BoxIR


@pytest.mark.verifies("VER-BOX-API-INTENT", id="TEST-BOX-API-INTENT")
def test_box_intent() -> None:
    """Convert literal dimensions to immutable geometry.

    Given: A Box with literal dimensions 60, 40 and 10 mm.
    When: Convert the Box to neutral geometry and attempt to change its length.
    Then: Dimensions are floats with the stated values; mutation is rejected.
    """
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
        pytest.param(Parameter("size_mm", 0), id="symbolic-zero"),
        pytest.param(Parameter("size_mm", -1), id="symbolic-negative"),
    ],
)
@pytest.mark.verifies("VER-BOX-API-DIMENSIONS", id="TEST-BOX-API-DIMENSIONS")
def test_invalid_dimensions(owner, index, bad) -> None:
    """Given: A Box dimension with an invalid literal or parameter value.
    When: Construct the public Box or its typed geometry directly.
    Then: ForgeError reports INVALID_DIMENSION during model_definition.
    """
    dimensions = [1, 2, 3]
    if owner is BoxIR and isinstance(bad, Parameter):
        dimensions[index] = bad.ir
    else:
        dimensions[index] = bad
    with pytest.raises(ForgeError) as caught:
        owner(*dimensions)
    assert caught.value.code == "INVALID_DIMENSION"
    assert caught.value.phase == "model_definition"
