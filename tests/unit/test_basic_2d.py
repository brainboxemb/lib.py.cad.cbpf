"""Public YAML-aligned planar primitive and named geometry contracts."""

import math

import pytest

from forge import (
    Ellipse2D,
    ForgeError,
    Polygon2D,
    RegularPolygon2D,
    RoundedRectangle2D,
    Sketch,
)
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.ir.extrude import ExtrudeIR


@pytest.mark.parametrize(
    ("profile", "command", "params"),
    [
        (
            RoundedRectangle2D(60, 40, radius=5),
            "sketch.rectangle.rounded",
            {"p0": [-30, -20], "p1": [30, 20], "radius": 5},
        ),
        (
            Ellipse2D(30, 60),
            "sketch.ellipse",
            {"center": [0, 0], "major": [0, 30], "minor_radius": 15, "axes": False},
        ),
        (
            RegularPolygon2D(sides=6, across_flats=13),
            "sketch.polygon.circumscribed",
            {"center": [0, 0], "diameter": 13, "sides": 6},
        ),
        (
            RegularPolygon2D(sides=6, across_corners=15),
            "sketch.polygon.circumscribed",
            {"center": [0, 0], "diameter": 15 * math.cos(math.pi / 6), "sides": 6},
        ),
    ],
)
def test_native_command_contract(profile, command, params):
    plan = ExtrudeTranslator().translate(ExtrudeIR(profile.to_ir(), 10))
    commands = SketchTranslator().translate(plan.sketch)
    assert commands[1].to_dict() == {"command": command, "params": params}


@pytest.mark.parametrize(
    "kwargs",
    [
        {"sides": 5, "across_flats": 13},
        {"sides": 6},
        {"sides": 6, "across_flats": 13, "across_corners": 15},
        {"sides": 6, "across_flats": 0},
    ],
)
def test_polygon_invalid(kwargs):
    with pytest.raises(ForgeError):
        RegularPolygon2D(**kwargs)


def test_shape2d_collection_and_validation():
    with pytest.raises(ForgeError):
        RoundedRectangle2D(60, 40, radius=20)
    with pytest.raises(ForgeError):
        Ellipse2D(20, 20)
    with Sketch() as sketch:
        RoundedRectangle2D(60, 40, radius=5).move(2, 3)
        Ellipse2D(20, 10)
        RegularPolygon2D(sides=6, across_flats=13)
    assert len(sketch.to_ir().entities) == 3
    assert sketch.to_ir().entities[0].position == (2, 3)
    contour = Polygon2D([(0, 0), (10, 0), (0, 10)])
    assert contour.segments.names == ("line1", "line2", "line3")
    assert not hasattr(contour, "segment_names")
    assert not hasattr(contour, "vertex_names")
