"""Offline named-reference collection contracts."""

from collections.abc import Mapping

import pytest

from forge import Box, Edges, ForgeError, Polygon2D, Sketch


def test_named_collections():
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
    assert profile.vertex_names() == body.vertices.names
    assert profile.segment_names() == body.segments.names
    assert body.vertices["b"].source is profile.vertices["b"].source
    assert body.segments["c"].index == 2
    assert body.fillet(1, edges=Edges.VERTICAL).vertices.names == body.vertices.names
    assert Box(10, 10, 10).vertices.names == ()


def test_sketch_extrusion_collections():
    with Sketch() as sketch:
        Polygon2D([("a", (0, 0)), ("b", (20, 0)), ("c", (0, 20))])
    body = sketch.extrude(10)
    assert body.vertices.names == ("a", "b", "c")
    assert body.segments.names == ("a", "b", "c")


def test_named_selector_ownership_and_wildcards():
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
    profile = Polygon2D([("a", (0, 0, 3)), ("b", (60, 0)), ("c", (0, 40))])
    body = profile.extrude(15)
    assert profile.segments.names == ("fillet_a", "a", "b", "c")
    assert body.segments.names == profile.segment_names()
    assert body.segments["fillet_a"].name == "fillet_a"


def test_named_reference_after_sketch_entity_move():
    with Sketch() as sketch:
        profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
        profile.move(10, 5)
    body = sketch.extrude(15)
    reference = profile.vertices["b"]
    result = body.fillet(2, edges=Edges.from_vertices(reference))
    assert result.to_ir().geometry.edges.names == ("b",)


def test_invalid_and_ambiguous_named_selectors():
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
