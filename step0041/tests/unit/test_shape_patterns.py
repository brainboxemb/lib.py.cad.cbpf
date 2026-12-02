"""Neutral patterns and named-cut history contracts."""

import pytest

from forge import Axis, Box, Cylinder, ForgeError, Plane, feature
from forge.backend.solidcraft.translators.shape import ShapeTranslator


def test_grid_plane_and_count():
    model = Box(10, 6, 4).rectangular_pattern(
        count=(3, 2), spacing=(30, 20), plane=Plane.XZ
    )
    plan = ShapeTranslator().translate_shape(model.to_ir())
    command = plan[-1].command.bind("seed", None).to_dict()
    assert command["params"]["dir1"] == [1, 0, 0]
    assert command["params"]["dir2"] == [0, 0, 1]
    assert command["params"]["count2"] == 2


def test_named_cut_is_distinct_from_body():
    plate = Box(200, 80, 10)
    cutter = Cylinder(d=8, h=20).move(x=-60)
    with feature("hole") as hole:
        plate = plate - cutter
    result = plate.linear_pattern(feature=hole, count=4, spacing=30)
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert plan[1].named_feature == "hole"
    assert plan[-1].command.feature_source == 1
    bound = plan[-1].command.bind("plate", None).bind_feature("ObservedCut")
    assert bound.to_dict()["params"]["features"] == ["ObservedCut"]
    assert "bodies" not in bound.to_dict()["params"]


def test_wrong_feature_owner():
    plate = Box(200, 80, 10)
    cutter = Cylinder(d=8, h=20)
    with feature("hole") as hole:
        plate = plate - cutter
    with pytest.raises(ForgeError):
        Box(20, 10, 5).linear_pattern(feature=hole, count=4, spacing=30)


def test_empty_feature():
    with pytest.raises(ForgeError):
        with feature("empty"):
            pass


def test_terminal_body_pattern():
    model = Box(10, 6, 4).linear_pattern(count=4, spacing=30, direction=Axis.Y)
    with pytest.raises(ForgeError):
        ShapeTranslator().translate_shape(model.move(x=2).to_ir())
