import math

import pytest

from cbpf import ForgeError, Polygon2D, Sketch
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator

POINTS = [(0, 0), (60, 0), (60, 20), (20, 20), (20, 40), (0, 40)]


def test_names_and_movement():
    contour = Polygon2D(
        [
            ("bottom", (0, 0)),
            (60, 0),
            ("line2", (60, 20)),
            (20, 20),
            (20, 40),
            ("left", (0, 40)),
        ]
    )
    assert contour.segments.names == (
        "bottom",
        "line3",
        "line2",
        "line4",
        "line5",
        "left",
    )
    assert contour.vertices.names == (
        "bottom",
        "vertex2",
        "line2",
        "vertex4",
        "vertex5",
        "left",
    )
    assert contour.move(5, 6).segments.names == contour.segments.names
    with Sketch() as sketch:
        profile = Polygon2D([("a", (0, 0)), ("b", (10, 0)), ("c", (0, 10))])
        assert profile.segments.names == profile.vertices.names == ("a", "b", "c")
        profile.move(2, 3)
    assert sketch.to_ir().entity_geometry(0).position == (2, 3)
    assert profile.segments.names == ("a", "b", "c")


@pytest.mark.parametrize("count", [4, 20, 100, 1000])
def test_one_native_draw_command(count):
    points = [
        (10 * math.cos(2 * math.pi * i / count), 10 * math.sin(2 * math.pi * i / count))
        for i in range(count)
    ]
    with Sketch() as sketch:
        Polygon2D(points)
    commands = SketchTranslator().translate(sketch.to_ir())
    assert len(commands) == 3
    assert commands[1].to_dict() == {
        "command": "sketch.line",
        "params": {"points": [list(p) for p in points], "closed": True},
    }


@pytest.mark.parametrize(
    "points",
    [[], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, 0)], [(0, 0), (math.nan, 0), (0, 1)]],
)
def test_invalid_vertices(points):
    with pytest.raises(ForgeError):
        Polygon2D(points)


def test_duplicate_explicit_names():
    with pytest.raises(ForgeError, match="Duplicate"):
        Polygon2D([("a", point) for point in POINTS])


def test_unnamed_vertices_and_edges():
    profile = Polygon2D(POINTS)
    assert profile.vertices.names == tuple(f"vertex{i}" for i in range(1, 7))
    assert profile.segments.names == tuple(f"line{i}" for i in range(1, 7))


def test_inline_vertex_name_collision():
    profile = Polygon2D([(0, 0), ("vertex1", (10, 0)), (0, 10)])
    assert profile.vertices.names == ("vertex2", "vertex1", "vertex3")
    assert profile.segments.names == ("line1", "vertex1", "line3")
