"""Verify public primitive authoring and translated SolidCraft commands."""

import math

import pytest

from cbpf import (
    Anchor,
    Axis,
    Cone,
    Ellipse2D,
    Parameter,
    Polygon2D,
    RegularPolygon2D,
    RoundedRectangle2D,
    Sketch,
    Torus,
    Vector,
)
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value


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
    """Translate authored planar profiles to SolidCraft sketch commands.

    Given: Four profiles and their independently specified command parameters.
    When: Translate an extrusion and its sketch.
    Then: The second sketch command has the exact name and parameter values.
    """
    plan = ExtrudeTranslator().translate(ExtrudeIR(profile.to_ir(), 10))
    commands = SketchTranslator().translate(plan.sketch)
    assert commands[1].to_dict() == {"command": command, "params": params}


@pytest.mark.parametrize("anchor", list(Anchor))
@pytest.mark.parametrize("top", [0, 10, 40, 60])
def test_oriented_cone_bounds(anchor, top):
    """Verify cone anchor bounds and symbolic command dimensions.

    Given: A diagonal cone with named diameter and height parameters, each anchor,
           and four top diameters.
    When: Calculate the independent bounds and translate the authored cone.
    Then: The center, parameter identities and SolidCraft command dimensions agree.
    """
    d = Parameter("d_mm", 40)
    h = Parameter("h_mm", 30)
    direction = Vector(1, -2, 3)
    shape = Cone(d=d, h=h, top_d=top, axis=direction, anchor=anchor)
    ir = shape.to_ir()
    axis = direction.unit_vector()
    expected = []
    for side, u in zip(anchor.vector, axis, strict=True):
        s = math.sqrt(1 - u**2)
        low = min(-20 * s, 30 * u - top * s / 2)
        high = max(20 * s, 30 * u + top * s / 2)
        expected.append(-side * (high - low) / 2)
    assert tuple(map(scalar_value, ir.primitive_center_coordinates())) == pytest.approx(
        expected
    )
    model = ModelIR((ir,))
    assert {p.name for p in model.parameters} == {"d_mm", "h_mm"}
    (step,) = ShapeTranslator().translate(model)
    command = step.command.to_dict()
    assert command["command"] == "solid.cone"
    assert command["params"]["diameter"] == "d_mm"
    assert command["params"]["height"] == "h_mm"
    assert command["params"]["top_diameter"] == top


def test_torus_bottom_symbolic_native_center():
    """Translate a bottom-anchored torus with a symbolic minor radius.

    Given: A major radius of 30 and named minor radius with default 5.
    When: Translate the bottom-anchored torus.
    Then: The command retains the minor parameter and symbolic center expression.
    """
    shape = Torus(major=30, minor=Parameter("minor_mm", 5), anchor=Anchor.BOTTOM)
    (step,) = ShapeTranslator().translate(ModelIR((shape.to_ir(),)))
    command = step.command.to_dict()
    assert command["command"] == "solid.torus"
    assert command["params"]["major"] == 30
    assert command["params"]["minor"] == "minor_mm"
    assert command["params"]["center"] == [0, 0, "(-(-minor_mm))"]


def test_frustum_axis_x_center():
    """Translate a centered X-axis frustum.

    Given: Base diameter 40, top diameter 60 and height 30 along X.
    When: Translate the authored cone.
    Then: The command base lies at (-15, 0, 0).
    """
    shape = Cone(d=40, h=30, top_d=60, axis=Axis.X)
    (step,) = ShapeTranslator().translate(ModelIR((shape.to_ir(),)))
    assert step.command.to_dict()["params"]["base"] == [-15, 0, 0]


def test_native_fillet_plan_and_names():
    """Bind named rounded polygon corners to SolidCraft fillet commands.

    Given: A named polygon with two 5 mm corner radii.
    When: Collect its sketch, translate and bind the segment names.
    Then: Named vertices and segments agree, and both fillet commands use
          the expected curve IDs and radii.
    """
    with Sketch() as sketch:
        profile = Polygon2D(
            [("a", (0, 0)), ("b", (60, 0, 5)), ("c", (60, 40)), ("d", (0, 40, 5))]
        )
        assert profile.segments.names == ("a", "fillet_b", "b", "c", "fillet_d", "d")
        assert profile.vertices.names == ("a", "b", "c", "d")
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
