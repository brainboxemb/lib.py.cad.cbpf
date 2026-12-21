"""Validate receiver-dependent drilling options directly in neutral IR."""

import pytest

from cbpf.ir import BoxIR, Shape3DIR
from cbpf.ir.primitives3d.hole import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    HoleIR,
    HoleThreadIR,
)
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize(
    ("option", "message"),
    [
        (CounterboreIR(6, 8), "Recess diameter must exceed drill diameter."),
        (CounterboreIR(12, 8), "Counterbore depth must be less than drill depth."),
        (CountersinkIR(6, 90), "Recess diameter must exceed drill diameter."),
        (HoleThreadIR("M6", depth=9), "Thread exceeds drill depth."),
    ],
)
def test_hole_option_applicability_preserves_diagnostic_order(option, message):
    """Given: A typed option that is invalid for a particular blind drill.
    When: Construct the receiver-dependent hole intent.
    Then: INVALID_HOLE is reported during model_definition with the stated message.
    """
    receiver = Shape3DIR(BoxIR(60, 40, 10))
    with pytest.raises(ForgeError) as caught:
        HoleIR(receiver, 6, 8, (0, 0, 5), (0, 0, -1), options=option)
    assert caught.value.code == "INVALID_HOLE"
    assert caught.value.phase == "model_definition"
    assert message in str(caught.value)


@pytest.mark.parametrize("option", [CounterboreIR(12, 8), HoleThreadIR("M6", depth=9)])
def test_hole_option_depth_not_limited_by_through_all(option):
    """Given: A typed option with a depth and an unbounded drill.
    When: Construct the through-all operation.
    Then: Retain the original option object and Depth.THROUGH_ALL.
    """
    receiver = Shape3DIR(BoxIR(60, 40, 10))
    intent = HoleIR(
        receiver, 6, Depth.THROUGH_ALL, (0, 0, 5), (0, 0, -1), options=option
    )
    assert intent.options is option
    assert intent.depth is Depth.THROUGH_ALL
