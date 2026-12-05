import pytest

from forge import Circle2D, ForgeError, Rectangle2D, Sketch
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator


@pytest.mark.verifies("VER-PROFSEL-POINT-WIRE", id="TEST-PROFSEL-POINT-WIRE")
def test_point_selection():
    with Sketch() as sketch:
        Rectangle2D(60, 40)
        Circle2D(d=8)
    shape = sketch.extrude(10, profiles=[(-20, 0)])
    plan = ExtrudeTranslator().translate(shape.to_ir().geometry)
    command = plan.command.bind_sketch(1, ())
    assert command.to_dict()["params"]["profiles"] == [{"point": [-20, 0]}]


@pytest.mark.parametrize(
    "points", [[], [(0, 0), (0, 0)], [(float("nan"), 0)], [(True, 0)]]
)
@pytest.mark.verifies("VER-PROFSEL-INVALID-POINTS", id="TEST-PROFSEL-INVALID-POINTS")
def test_invalid_points(points):
    with Sketch() as sketch:
        Circle2D(d=8)
    with pytest.raises(ForgeError):
        sketch.extrude(10, profiles=points)


@pytest.mark.verifies("VER-PROFSEL-GRID-INTENT", id="TEST-PROFSEL-GRID-INTENT")
def test_pattern_subset_and_complement():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        grid = sketch.rectangular_pattern(seed, count=(3, 1), spacing=20)
    source = sketch.to_ir()
    assert grid.select([(0, 0)])._intent.selected_indices(source) == ((0, 0),)
    assert grid.exclude([(0, 0)])._intent.selected_indices(source) == (
        (1, 0),
        (2, 0),
    )


@pytest.mark.verifies("VER-PROFSEL-FOREIGN-GRID", id="TEST-PROFSEL-FOREIGN-GRID")
def test_other_sketch_is_rejected():
    with Sketch():
        seed = Circle2D(d=8)
        # Pattern source remains owner-local.
    with Sketch() as first:
        seed = Circle2D(d=8)
        grid = first.rectangular_pattern(seed, count=(3, 1), spacing=20)
    with Sketch() as second:
        Circle2D(d=8)
    with pytest.raises(ForgeError):
        second.extrude(10, profiles=grid.select([(0, 0)]))
