"""Independent contour transformations retain ownership and exact authored geometry."""

import pytest

from cbpf import (
    ArcTo,
    Axis,
    Close,
    Edges,
    ForgeError,
    Parameter,
    Path2D,
    Polygon2D,
    Sketch,
    Start,
)
from cbpf.ir.operations.profile import Copy2DIR, Mirror2DIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch import ArcThroughSegmentIR, ContourIR, Move2DIR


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
    intent = sketch.to_ir()
    moved_seed, moved_copy, mirrored_copy = intent.entities
    assert isinstance(moved_seed, Move2DIR)
    assert isinstance(moved_copy, Move2DIR)
    assert isinstance(moved_copy.source, Copy2DIR)
    assert isinstance(mirrored_copy, Mirror2DIR)
    assert isinstance(mirrored_copy.source, Copy2DIR)
    assert moved_copy.source.source is moved_seed.source
    assert mirrored_copy.source.source is moved_seed.source
    assert tuple(moved_copy.operations) == (moved_copy.source, moved_copy)
    assert tuple(mirrored_copy.operations) == (
        mirrored_copy.source,
        mirrored_copy,
    )
    assert tuple(intent.operations) == ()
    first, second, third = intent.entity_geometries()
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
    assert isinstance(original, Move2DIR)
    assert isinstance(reflected, Mirror2DIR)
    assert isinstance(reflected.source, Copy2DIR)
    assert reflected.source.source is original
    assert reflected.operations[0] is reflected.source
    assert reflected.operations[1] is reflected
    assert original.offset == (12, 4)
    assert original.source is seed.to_ir()
    geometry = reflected.entity_geometry()
    assert geometry.position == (12, -4)
    arc = geometry.segments[0]
    assert isinstance(arc, ArcThroughSegmentIR)
    assert arc.through == (5, -5)
    assert mirrored.segments.names == moved.segments.names
    assert seed.to_ir().to_dict()["position"] == [0, 0]
    assert mirrored.segments["arc1"].source is reflected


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


def test_standalone_transformed_named_references():
    """Given: A copied and reflected standalone named polygon.
    When: Extrude it and select a vertex or straight segment.
    Then: Preserve the new reference identity and refuse the original owner's reference.
    """
    seed = Polygon2D([("a", (0, 0)), ("b", (20, 0)), ("c", (0, 10))])
    duplicate = seed.copy()
    reflected = duplicate.mirror(Axis.Y)
    reference = reflected.vertices["b"]
    body = reflected.extrude(10)
    assert reference.source is reflected.to_ir()
    assert body.vertices["b"].source is reference.source
    assert duplicate.vertices["b"].source is not reference.source
    assert body.segments.names == reflected.segments.names
    result = body.fillet(1, edges=Edges.from_vertices(reference))
    assert result.to_ir().geometry.edges.names == ("b",)
    with pytest.raises(ForgeError):
        body.fillet(1, edges=Edges.from_vertices(seed.vertices["b"]))
