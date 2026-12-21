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
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.construction.primitives2d import circle, straight_slot
from cbpf.frontend.construction.primitives3d import box
from cbpf.shared.geometry import Anchor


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
    assert sketch.to_ir().entity_geometry(0).position == (2, 3)
    contour = Polygon2D([(0, 0), (10, 0), (0, 10)])
    assert contour.segments.names == ("line1", "line2", "line3")
    assert not hasattr(contour, "segment_names")
    assert not hasattr(contour, "vertex_names")


@pytest.mark.parametrize("radius", [0, -1, float("inf")])
def test_bad_radius(radius):
    """Reject invalid polygon corner radii.

    Given: A triangular polygon with a zero, negative or infinite corner radius.
    When: Construct the polygon.
    Then: ForgeError rejects the radius.
    """
    with pytest.raises(ForgeError):
        Polygon2D([(0, 0), (10, 0, radius), (0, 10)])


def test_generated_label_collision():
    """Reject a user name that collides with a generated fillet label.

    Given: A polygon with the explicit label fillet_vertex2 and a rounded vertex.
    When: Construct the polygon.
    Then: ForgeError reports the name collision.
    """
    with pytest.raises(ForgeError, match="collides"):
        Polygon2D([("fillet_vertex2", (0, 0)), (10, 0, 2), (0, 10)])


def test_mixed_inline_names_and_radii():
    """Retain explicit names and generate names for unnamed rounded corners.

    Given: A four-vertex polygon with mixed explicit names and radii.
    When: Construct the polygon and inspect its references.
    Then: Vertex and segment names match the expected ordered lists.
    """
    profile = Polygon2D([("a", (0, 0)), ("b", (60, 0, 5)), (60, 40, 2), (0, 40)])
    assert profile.vertices.names == ("a", "b", "vertex3", "vertex4")
    assert profile.segments.names == (
        "a",
        "fillet_b",
        "b",
        "fillet_vertex3",
        "line3",
        "line4",
    )


def test_typed_construction_does_not_register_roots():
    """Given: An active model owner and prepared planar and solid IR.
    When: Construct the IR without allocating public handles.
    Then: Retain dimensions and do not change the root registry.
    """
    with collect_roots() as roots:
        disk = circle(d=20, r=None)
        slot = straight_slot("center_to_center", (0, 0), (12, 0), 4)
        solid = box(10, 20, 30, anchor=Anchor.BOTTOM, name="Block")
        assert not roots
        assert disk.diameter == 20
        assert slot.p1 == (12, 0)
        assert solid.geometry.length == 10
        assert solid.name == "Block"
