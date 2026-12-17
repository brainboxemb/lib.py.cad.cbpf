"""Offline named-reference collection contracts."""

from collections.abc import Mapping

import pytest

from cbpf import Axis, Box, Edges, ForgeError, Hole, Loft, Polygon2D, Sketch, feature
from cbpf.ir.operations.history import OperationIR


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


@pytest.mark.parametrize("kind", ["extrude", "revolve", "loft"])
@pytest.mark.verifies("VER-SHAPE-PROFILE-ORIGIN", id="TEST-SHAPE-PROFILE-ORIGIN")
def test_generic_profile_origin_and_ordered_sources(kind):
    """Given: Distinct profile-producing operations and a receiver modification.
    When: Resolve the original source through the common operation collection.
    Then: Preserve exact profiles, ordering, source identity and copy boundaries.
    """
    with Sketch("First") as first:
        Polygon2D([("a", (0, 2)), ("b", (10, 2)), ("c", (10, 5)), ("d", (0, 5))])
    if kind == "extrude":
        body = first.extrude(10)
        sources = (first.to_ir(),)
    elif kind == "revolve":
        body = first.revolve(axis=Axis.X)
        sources = (first.to_ir(),)
    else:
        with Sketch("Second", offset=12) as second:
            Polygon2D(
                [("e", (0, 2)), ("f", (8, 2)), ("g", (8, 5)), ("h", (0, 5))]
            )
        body = Loft([first, second])
        sources = (first.to_ir(), second.to_ir())
    root = body.to_ir()
    assert isinstance(root.producer, OperationIR)
    assert tuple(map(id, root.producer.operands().by_role("profile"))) == tuple(
        map(id, sources)
    )
    assert root.operations.source_path("profile") == (root,)
    with feature("drill") as drill:
        drilled = body + Hole(d=2, depth=2).at(5, 3, 0)
    repeated = drilled.linear_pattern(feature=drill, count=2, spacing=2)
    result = repeated.chamfer(0.5, edges=Edges.from_vertices("b"))
    expected = (result.to_ir(), repeated.to_ir(), drilled.to_ir(), root)
    assert tuple(map(id, result.to_ir().operations.source_path("profile"))) == tuple(
        map(id, expected)
    )
    assert result.vertices["b"].source is body.vertices["b"].source
    copied = result.copy()
    assert copied.to_ir().operations.source_path("profile") == ()
    path = copied.to_ir().operations.source_path("profile", include_definition=True)
    assert path[0] is copied.to_ir() and path[-1] is root


@pytest.mark.verifies("VER-SHAPE-PROFILE-AMBIGUITY", id="TEST-SHAPE-PROFILE-AMBIGUITY")
def test_loft_does_not_merge_equal_names_from_distinct_sections():
    """Given: Two distinct Loft sections using identical local vertex names.
    When: Inspect the role collection and attempt a bare named selector.
    Then: Keep exact section objects; reject the ambiguous bare name.
    """
    with Sketch("First") as first:
        Polygon2D([("a", (0, 0)), ("b", (10, 0)), ("c", (0, 10))])
    with Sketch("Second", offset=12) as second:
        Polygon2D([("a", (0, 0)), ("b", (8, 0)), ("c", (0, 8))])
    body = Loft([first, second])
    profiles = body.to_ir().producer.operands().by_role("profile")
    assert profiles[0] is first.to_ir()
    assert profiles[1] is second.to_ir()
    with pytest.raises(ForgeError, match="same name"):
        body.chamfer(1, edges=Edges.from_vertices("a"))
