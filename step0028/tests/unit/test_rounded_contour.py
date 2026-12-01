import pytest

from forge import ForgeError, Polygon2D, Sketch
from forge.backend.solidcraft.translators.sketch import SketchTranslator


def test_native_fillet_plan_and_names():
    with Sketch() as sketch:
        profile = Polygon2D(
            [("a", (0, 0)), ("b", (60, 0, 5)), ("c", (60, 40)), ("d", (0, 40, 5))]
        )
        assert profile.segment_names() == ("a", "fillet_b", "b", "c", "fillet_d", "d")
        assert profile.vertex_names() == ("a", "b", "c", "d")
    commands = SketchTranslator().translate(sketch.to_ir())
    assert len(commands) == 5
    assert commands[1].to_dict()["command"] == "sketch.line"
    binding = {"a": "x10", "b": "x30", "c": "x4", "d": "x12"}
    assert commands[2].bind_curves(binding).to_dict() == {
        "command": "sketch.fillet",
        "params": {"a": "x10", "b": "x30", "radius": 5},
    }
    assert commands[3].bind_curves(binding).to_dict() == {
        "command": "sketch.fillet",
        "params": {"a": "x4", "b": "x12", "radius": 5},
    }


@pytest.mark.parametrize("radius", [0, -1, float("inf")])
def test_bad_radius(radius):
    with pytest.raises(ForgeError):
        Polygon2D([(0, 0), (10, 0, radius), (0, 10)])


def test_generated_label_collision():
    with pytest.raises(ForgeError, match="collides"):
        Polygon2D([("fillet_vertex2", (0, 0)), (10, 0, 2), (0, 10)])


def test_mixed_inline_names_and_radii():
    profile = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0, 5)), (60, 40, 2), (0, 40)]
    )
    assert profile.vertex_names() == ("a", "b", "vertex3", "vertex4")
    assert profile.segment_names() == (
        "a",
        "fillet_b",
        "b",
        "fillet_vertex3",
        "line3",
        "line4",
    )
