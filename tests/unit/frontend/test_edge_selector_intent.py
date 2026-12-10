"""Frontend named edge selector validation and contour ownership."""

import pytest

from cbpf import Edges, ForgeError, Polygon2D


@pytest.mark.parametrize("names", [("a", "a"), ("a", ""), ("a", 3)])
def test_between_requires_two_distinct_exact_names(names):
    """Given: Repeated, empty or non-string segment names.
    When: Construct a between selector.
    Then: Reject invalid names.
    """
    with pytest.raises(ForgeError):
        Edges.between(*names)


def test_group_preserves_typed_reference_ownership():
    """Given: Two separate contours with identical vertex names.
    When: Combine a local selector with a foreign typed vertex and apply it.
    Then: Reject the foreign contour reference.
    """
    first = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    other = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    selection = Edges.at_end("b") + Edges.from_vertices(other.vertices["a"])
    with pytest.raises(ForgeError, match="another contour"):
        first.fillet(1, edges=selection)


def test_invalid_endpoint_selector():
    """Given: Empty, whitespace or non-string endpoint names.
    When: Construct a start selector.
    Then: Reject each invalid name.
    """
    for value in ("", " ", 3):
        with pytest.raises(ForgeError):
            Edges.at_start(value)
