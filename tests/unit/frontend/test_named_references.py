"""Offline named-reference collection contracts."""

from collections.abc import Mapping

import pytest

from cbpf import Box, Edges, ForgeError, Polygon2D, Sketch
from cbpf.frontend.authoring import collect_roots


def test_named_collections():
    """Expose immutable named reference collections.

    Given: A named quadrilateral profile and its extrusion.
    When: Inspect vertex and segment mappings and derived bodies.
    Then: Names, ordering, identity and read-only mapping contracts are retained.
    """
    profile = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    )
    body = profile.extrude(15)
    for collection in (
        profile.vertices,
        profile.segments,
        body.vertices,
        body.segments,
    ):
        assert isinstance(collection, Mapping)
        assert collection.names == ("a", "b", "c", "d")
        assert tuple(collection.keys()) == collection.names
        assert tuple(collection) == collection.names
        assert tuple(ref.name for ref in collection.values()) == collection.names
        assert tuple(name for name, _ in collection.items()) == collection.names
        assert len(collection) == 4 and "b" in collection
        assert collection["b"].name == "b"
        with pytest.raises(KeyError):
            collection["missing"]
        assert not hasattr(collection, "__setitem__")
    assert profile.vertices.names == body.vertices.names
    assert profile.segments.names == body.segments.names
    assert body.vertices["b"].source is profile.vertices["b"].source
    assert body.segments["c"].index == 2
    assert body.fillet(1, edges=Edges.VERTICAL).vertices.names == body.vertices.names
    assert Box(10, 10, 10).vertices.names == ()


def test_sketch_extrusion_collections():
    """Propagate named contour references through sketch extrusion.

    Given: A sketch containing one named triangular polygon.
    When: Extrude the sketch and inspect its reference collections.
    Then: The vertex and segment names are available in authored order.
    """
    with Sketch() as sketch:
        Polygon2D([("a", (0, 0)), ("b", (20, 0)), ("c", (0, 20))])
    body = sketch.extrude(10)
    assert body.vertices.names == ("a", "b", "c")
    assert body.segments.names == ("a", "b", "c")


def test_named_selector_ownership_and_wildcards():
    """Resolve selectors against their authored owner.

    Given: A named profile and another equal but independent profile.
    When: Select explicit vertices and wildcard profile edges for modifiers.
    Then: Valid names become edge intent; a foreign owner is rejected.
    """
    profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
    body = profile.extrude(15)
    selected = body.fillet(2, edges=Edges.from_vertices(body.vertices["b"]))
    assert selected.to_ir().geometry.edges.names == ("b",)
    selected = body.chamfer(1, edges=Edges.from_profile("*", sides="both"))
    assert selected.to_ir().geometry.edges.names == ("a", "b", "c")
    other = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
    with pytest.raises(ForgeError):
        body.fillet(2, edges=Edges.from_vertices(other.vertices["b"]))


def test_rounded_segments_include_native_fillet_labels():
    """Expose the rounded corner's authored segment name.

    Given: A named triangular contour with a rounded first vertex.
    When: Extrude and inspect profile and body segment collections.
    Then: The fillet_a segment is retained by name.
    """
    profile = Polygon2D([("a", (0, 0, 3)), ("b", (60, 0)), ("c", (0, 40))])
    body = profile.extrude(15)
    assert profile.segments.names == ("fillet_a", "a", "b", "c")
    assert body.segments.names == profile.segments.names
    assert body.segments["fillet_a"].name == "fillet_a"


def test_named_reference_after_sketch_entity_move():
    """Preserve named ownership after sketch placement.

    Given: A named profile moved within a sketch.
    When: Extrude the sketch and fillet an authored vertex.
    Then: The exact named vertex is preserved as the edge selection.
    """
    with Sketch() as sketch:
        profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
        profile.move(10, 5)
    body = sketch.extrude(15)
    reference = profile.vertices["b"]
    result = body.fillet(2, edges=Edges.from_vertices(reference))
    assert result.to_ir().geometry.edges.names == ("b",)


def test_invalid_and_ambiguous_named_selectors():
    """Reject empty, wrong-kind or ambiguous named references.

    Given: Named profiles with missing or duplicate selector names.
    When: Request invalid edge selections or duplicate vertex collections.
    Then: The public API fails rather than guessing a matching reference.
    """
    profile = Polygon2D([("a", (0, 0)), ("b", (20, 0)), ("c", (0, 20))])
    body = profile.extrude(10)
    with pytest.raises(ForgeError):
        Edges.from_vertices()
    with pytest.raises(ForgeError):
        Edges.from_profile(body.vertices["a"])
    with pytest.raises(ForgeError):
        body.fillet(2, edges=Edges.from_vertices("missing*"))
    with Sketch() as sketch:
        Polygon2D([("a", (0, 0)), ("b", (20, 0)), ("c", (0, 20))])
        Polygon2D([("a", (40, 0)), ("b", (60, 0)), ("c", (40, 20))])
    with pytest.raises(ForgeError, match="same name"):
        _ = sketch.extrude(10).vertices


def test_mixed_union_preserves_order_identity_and_registration():
    """Resolve each named member without changing other selector members.

    Given: Two independent equal contours and a body extruded from one.
    When: Apply mixed union selectors with foreign or repeated names.
    Then: Reject the foreign reference without changing roots; preserve
    valid member order, deduplicated names and the unrelated root.
    """
    with collect_roots() as roots:
        profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
        body = profile.extrude(15)
        other = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
        original = tuple(roots.items())
        invalid = Edges.VERTICAL + Edges.from_vertices(other.vertices["b"])
        with pytest.raises(ForgeError, match="another contour"):
            body.fillet(1, edges=invalid)
        assert tuple(roots.items()) == original

        selection = (
            Edges.from_vertices(body.vertices["b"], "*", "b")
            + Edges.HORIZONTAL
            + Edges.from_profile("c", "*", "c", sides="top")
        )
        result = body.fillet(1, edges=selection)
        expected = (
            Edges.from_vertices("b", "a", "c")
            + Edges.HORIZONTAL
            + Edges.from_profile("c", "a", "b", sides="top")
        )
        actual = result.to_ir().geometry.edges
        assert actual == expected
        assert actual.members[1] is Edges.HORIZONTAL
        assert list(roots.values()) == [other, result]


def test_unused_ambiguous_segment_collection_is_not_resolved():
    """Vertex selection must not construct an unused segment collection.

    Given: Two contours with unique vertices but a duplicate segment name.
    When: Inspect segments and apply a mixed selector using only vertices.
    Then: Segment inspection fails but the vertex selection succeeds.
    """
    with Sketch() as sketch:
        Polygon2D([("a", (0, 0, 3)), ("b", (60, 0)), ("c", (0, 40))])
        Polygon2D([("fillet_a", (80, 0)), ("d", (100, 0)), ("e", (80, 20))])
    body = sketch.extrude(15)
    with pytest.raises(ForgeError, match="same name"):
        _ = body.segments
    result = body.fillet(1, edges=Edges.VERTICAL + Edges.from_vertices("b"))
    assert result.to_ir().geometry.edges == (Edges.VERTICAL + Edges.from_vertices("b"))
