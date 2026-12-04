"""Independent contour transformations retain ownership and exact authored geometry."""

import pytest

from forge import (
    ArcTo,
    Axis,
    Close,
    ForgeError,
    Parameter,
    Path2D,
    Polygon2D,
    Sketch,
    Start,
)
from forge.ir.scalar import scalar_value
from forge.ir.sketch import ArcThroughSegmentIR, ContourIR, ProfileMoveIR


@pytest.mark.verifies("VER-CMIRROR-OWNED-COPY", id="TEST-CMIRROR-OWNED-COPY")
def test_independent_owned_copy_and_mirror():
    """Keep copied sketch contours independent.

    Given: A named symbolic polygon inside one sketch.
    When: Copy, mirror and move the independent contours.
    Then: Ownership, segment names, radii and symbolic reflected vertices survive.
    """
    width = Parameter("width_mm", 10)
    with Sketch() as sketch:
        seed = Polygon2D([("a", (2, 3, 1)), ("b", (width, 3)), ("c", (2, 8))])
        duplicate = seed.copy()
        assert duplicate is not seed
        assert duplicate.vertices["a"].source is not seed.vertices["a"].source
        duplicate.move(30, 2)
        mirrored = seed.copy().mirror(Axis.Y)
        seed.move(0, 7)
        assert mirrored.segments.names == seed.segments.names
    first, second, third = sketch.to_ir().entities
    assert isinstance(first, ContourIR)
    assert isinstance(second, ContourIR)
    assert isinstance(third, ContourIR)
    assert first.position == (0, 7)
    assert second.position == (30, 2)
    assert third.position == (0, 0)
    assert first.vertices[0].radius == third.vertices[0].radius == 1
    assert scalar_value(third.vertices[1].point[0]) == -10
    assert third.vertices[1].point[0].to_dict()["type"] == "negate"
    assert third.vertices[0].point == (-2, 3)


@pytest.mark.verifies("VER-CMIRROR-STANDALONE", id="TEST-CMIRROR-STANDALONE")
def test_standalone_moved_arc_mirror_preserves_source_and_offset():
    """Reflect a moved standalone arc contour.

    Given: An arc contour with a separate translation.
    When: Copy and mirror about its X axis.
    Then: The reflected arc and offset are correct; the original is unchanged.
    """
    seed = Path2D([Start(0, 0), ArcTo(through=(5, 5), end=(10, 0)), Close()])
    moved = seed.move(12, 4)
    mirrored = moved.copy().mirror(Axis.X)
    original, reflected = moved.to_ir(), mirrored.to_ir()
    assert isinstance(original, ProfileMoveIR)
    assert isinstance(reflected, ProfileMoveIR)
    assert original.offset == (12, 4)
    assert reflected.offset == (12, -4)
    assert isinstance(reflected.source, ContourIR)
    arc = reflected.source.segments[0]
    assert isinstance(arc, ArcThroughSegmentIR)
    assert arc.through == (5, -5)
    assert mirrored.segments.names == moved.segments.names
    assert seed.to_ir().to_dict()["position"] == [0, 0]


@pytest.mark.verifies("VER-CMIRROR-INVALID-OWNER", id="TEST-CMIRROR-INVALID-OWNER")
def test_contour_transform_scope_is_explicit():
    """Reject transformations outside the contour owner.

    Given: Standalone and sketch-owned polygons in distinct contexts.
    When: Try invalid copy scopes and a nonplanar mirror axis.
    Then: Each invalid ownership or direction raises ForgeError.
    """
    standalone = Polygon2D([(0, 0), (10, 0), (0, 10)])
    with Sketch():
        owned = Polygon2D([(0, 0), (10, 0), (0, 10)])
        with pytest.raises(ForgeError):
            standalone.copy()
        with pytest.raises(ForgeError):
            owned.mirror(Axis.Z)
    with pytest.raises(ForgeError):
        owned.copy()
    with Sketch():
        with pytest.raises(ForgeError):
            owned.mirror(Axis.Y)
