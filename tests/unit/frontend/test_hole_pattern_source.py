"""Validate which applied holes may be selected as pattern sources."""

import pytest

from cbpf import Box, ForgeError, Hole, Polygon2D, Sketch, Vector


@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "path"])
@pytest.mark.verifies(
    "VER-HOLE-UNSUPPORTED-PATTERN", id="TEST-HOLE-UNSUPPORTED-PATTERN"
)
def test_composed_hole_is_not_a_native_pattern_source(kind):
    """Given: Applied composite drilling intent and a valid applied single hole.
    When: Request a feature pattern using each exact authored source.
    Then: Reject the composite with INVALID_FEATURE and accept the single source.
    """
    direction = Vector(0, 0, -1)
    first = Hole(d=6, direction=direction).at(0, 0, 5)
    second = Hole(d=6, direction=direction).at(10, 0, 5)
    seat = first + second
    plate = Box(100, 80, 10) + seat
    single = Hole(d=6, direction=direction).at(0, 0, 5)
    receiver = Box(100, 80, 10) + single
    if kind == "path":
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (50, 0), (50, 20), (0, 20)])
        options = {"path": path, "count": 3, "spacing": 20}
    elif kind == "rectangular":
        options = {"count": (3, 2), "spacing": 20}
    elif kind == "linear":
        options = {"count": 3, "spacing": 20}
    else:
        options = {"count": 3}

    # An otherwise invalid request could make the negative test pass for the
    # wrong reason; the same options must work with a valid applied source.
    accepted = getattr(receiver, f"{kind}_pattern")(single, **options)
    assert accepted.to_ir().geometry.operation_refs == (0,)
    with pytest.raises(ForgeError) as caught:
        getattr(plate, f"{kind}_pattern")(seat, **options)
    assert caught.value.code == "INVALID_FEATURE"
    assert caught.value.phase == "model_definition"
