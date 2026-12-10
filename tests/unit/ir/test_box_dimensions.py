"""Validate direct BoxIR dimensions without frontend authoring."""

import pytest

from cbpf.ir import BoxIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.shared.diagnostics import ForgeError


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
        pytest.param(ParameterIR("size_mm", LiteralIR(0), "mm"), id="symbolic-zero"),
        pytest.param(
            ParameterIR("size_mm", LiteralIR(-1), "mm"), id="symbolic-negative"
        ),
    ],
)
@pytest.mark.verifies("VER-BOX-IR-DIMENSIONS", id="TEST-BOX-IR-DIMENSIONS")
def test_invalid_dimensions(index, bad) -> None:
    """Reject invalid dimensions in direct neutral geometry.

    Given: A BoxIR dimension with an invalid literal or parameter value.
    When: Construct BoxIR directly without public authoring.
    Then: ForgeError reports INVALID_DIMENSION during model_definition.
    """
    dimensions = [1, 2, 3]
    dimensions[index] = bad
    with pytest.raises(ForgeError) as caught:
        BoxIR(*dimensions)
    assert caught.value.code == "INVALID_DIMENSION"
    assert caught.value.phase == "model_definition"
