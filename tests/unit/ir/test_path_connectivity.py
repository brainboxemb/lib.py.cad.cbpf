"""Common connectivity must preserve the existing material and seed roles."""

import pytest

from cbpf.ir.primitives2d.path import (
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


def test_open_and_closed_paths_share_vertices_and_segments() -> None:
    """Given: The same ordered vertices and segments in two paths.
    When: Construct open and closed connectivity.
    Then: Preserve the authored identity and distinct material roles.
    """
    vertices = (
        PathVertexIR((0, 0), "a"),
        PathVertexIR((10, 0), "b"),
        PathVertexIR((10, 10), "c"),
    )
    segments = (LineSegmentIR("ab"), LineSegmentIR("bc"))
    open_vertices = tuple(PathVertexIR(v.point) for v in vertices)
    open_path = PathIR(open_vertices, segments, closed=False)
    closed_path = PathIR(vertices, (*segments, LineSegmentIR("ca")))
    assert open_path.vertices is open_vertices
    assert closed_path.vertices is vertices
    assert open_path.points == ((0, 0), (10, 0), (10, 10))
    assert not open_path.is_profile_expression()
    assert closed_path.is_profile_expression()
    assert open_path.shared_vertex_index("ab", "bc") == 1
    assert closed_path.shared_vertex_index("ca", "ab") == 0
    assert open_path.to_dict()["type"] == "open_chain"
    assert closed_path.to_dict()["type"] == "contour"
    assert open_path.solver_seed_values() == (0, 0, 10, 0, 10, 10)
    assert closed_path.solver_seed_values() == (0, 0, 0, 0, 10, 0, 10, 10)
    with pytest.raises(ForgeError):
        open_path.with_position((5, 0))
    with pytest.raises(ForgeError):
        PathIR(vertices, segments, closed=False)
    with pytest.raises(ForgeError):
        PathIR(vertices, segments)


def test_tangent_arc_remains_open_only() -> None:
    """Given: A line followed by a tangent arc.
    When: Inspect the path and request unsupported solver seeds.
    Then: Retain the open path and refuse unsupported construction.
    """
    vertices = (
        PathVertexIR((0, 0)),
        PathVertexIR((10, 0)),
        PathVertexIR((20, 10)),
    )
    path = PathIR(
        vertices, (LineSegmentIR("line1"), TangentArcSegmentIR("arc2")), closed=False
    )
    assert path.segment_names() == ("line1", "arc2")
    with pytest.raises(ForgeError):
        path.solver_seed_values()
    with pytest.raises(ForgeError):
        PathIR(
            vertices,
            (TangentArcSegmentIR("arc1"), LineSegmentIR("line2")),
            closed=False,
        )


def test_open_path_has_one_sketch_entity_and_derived_role() -> None:
    """Given: One open path in a sketch.
    When: Inspect and serialize the sketch.
    Then: Derive the role from one authored entity without duplication.
    """
    path = PathIR(
        (PathVertexIR((0, 0)), PathVertexIR((10, 0))),
        (LineSegmentIR("line1"),),
        closed=False,
    )
    sketch = SketchIR("Open", Plane.XY, (path,))
    assert sketch.open_path is path
    assert sketch.entity_source(0) is path
    assert sketch.entity_geometry(0) is path
    assert sketch.to_dict()["entities"] == [path.to_dict()]
    assert "open_chain" not in sketch.to_dict()
    with pytest.raises(ForgeError):
        SketchIR("Mixed", Plane.XY, (path, path))
