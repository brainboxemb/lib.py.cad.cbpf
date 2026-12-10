"""Verify planar primitive validation and sketch collection."""

import pytest

from cbpf import (
    Ellipse2D,
    ForgeError,
    Polygon2D,
    RegularPolygon2D,
    RoundedRectangle2D,
    Sketch,
)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"sides": 5, "across_flats": 13},
        {"sides": 6},
        {"sides": 6, "across_flats": 13, "across_corners": 15},
        {"sides": 6, "across_flats": 0},
    ],
)
def test_polygon_invalid(kwargs):
    """Reject invalid regular polygon dimensions.

    Given: Odd sides with across-flats size, missing or conflicting sizes, or zero size.
    When: Construct a regular polygon.
    Then: ForgeError rejects each invalid argument combination.
    """
    with pytest.raises(ForgeError):
        RegularPolygon2D(**kwargs)


def test_shape2d_collection_and_validation():
    """Check planar primitive validation, collection and contour naming.

    Given: Invalid rounded rectangle and ellipse sizes, three valid sketch entities,
           and a triangular polygon.
    When: Construct the profiles and inspect collected IR and named segments.
    Then: Invalid sizes are rejected; entity count, position and segment names agree.
    """
    with pytest.raises(ForgeError):
        RoundedRectangle2D(60, 40, radius=20)
    with pytest.raises(ForgeError):
        Ellipse2D(20, 20)
    with Sketch() as sketch:
        RoundedRectangle2D(60, 40, radius=5).move(2, 3)
        Ellipse2D(20, 10)
        RegularPolygon2D(sides=6, across_flats=13)
    assert len(sketch.to_ir().entities) == 3
    assert sketch.to_ir().entities[0].position == (2, 3)
    contour = Polygon2D([(0, 0), (10, 0), (0, 10)])
    assert contour.segments.names == ("line1", "line2", "line3")
    assert not hasattr(contour, "segment_names")
    assert not hasattr(contour, "vertex_names")
