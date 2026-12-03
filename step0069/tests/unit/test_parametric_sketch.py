from pathlib import Path

import pytest

from forge import (
    Circle2D,
    Close,
    Direction,
    Left,
    Parameter,
    Path2D,
    Polygon2D,
    Rectangle2D,
    Right,
    Start,
    Up,
)
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.backend.solidcraft.translators.primitives2d.contour import ContourTranslator
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.forge import Forge
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ContourIR


def test_script_retains_planar_dimensions_and_extrusion(tmp_path: Path):
    script = tmp_path / "model.py"
    script.write_text(
        "from forge import Rectangle2D, Sketch, Circle2D\n"
        "width_mm = 60\n"
        "depth_mm = 40\n"
        "hole_mm = 8\n"
        "height_mm = 10\n"
        "with Sketch('Plate') as sketch:\n"
        "    Rectangle2D(width_mm, depth_mm)\n"
        "    Circle2D(d=hole_mm)\n"
        "sketch.extrude(height_mm)\n"
    )
    model = Forge().load_file_model(script)
    assert [p.name for p in model.parameters] == [
        "width_mm",
        "depth_mm",
        "hole_mm",
        "height_mm",
    ]
    root = model.objects[0]
    assert isinstance(root, ShapeIR)
    intent = root.geometry
    assert isinstance(intent, ExtrudeIR)
    plan = ExtrudeTranslator().translate(intent)
    commands = SketchTranslator().translate(plan.sketch)
    assert commands[1].to_dict()["params"] == {
        "center": [0, 0],
        "corner": ["(0 mm + (width_mm) / 2)", "(0 mm + (depth_mm) / 2)"],
    }
    assert commands[2].to_dict()["params"]["diameter"] == "hole_mm"
    assert (
        plan.command.bind_sketch(7, ()).to_dict()["params"]["distance"] == "height_mm"
    )


@pytest.mark.parametrize(
    ("direction", "expected"),
    [
        (None, "positive"),
        (Direction.BOTH, "symmetric"),
        (Direction.NEGATIVE, "negative"),
    ],
)
def test_symbolic_extrusion_direction(direction, expected):
    size = Parameter("depth_mm", 10)
    intent = Circle2D(d=20).extrude(size, dir=direction).to_ir().geometry
    assert isinstance(intent, ExtrudeIR)
    plan = ExtrudeTranslator().translate(intent)
    assert plan.command.distance == "depth_mm"
    assert plan.command.direction == expected


def test_direct_symbolic_rectangle():
    width = Parameter("width_mm", 60)
    model = ModelIR((Rectangle2D(width, 40).extrude(10).to_ir(),))
    assert model.parameters[0].name == "width_mm"


@pytest.mark.parametrize("kind", ["polygon", "path"])
def test_symbolic_contour_coordinates_and_radius(kind):
    width = Parameter("width_mm", 60)
    radius = Parameter("radius_mm", 5)
    if kind == "polygon":
        profile = Polygon2D([(0, 0), (width, 0, radius), (width, 20), (0, 20)])
    else:
        profile = Path2D(
            [Start(0, 0), Right(width), Up(20, radius=radius), Left(width), Close()]
        )
    contour = profile.to_ir()
    assert isinstance(contour, ContourIR)
    assert contour.vertices[1].radius is radius.ir
    commands = ContourTranslator().translate(contour)
    assert commands[0].to_dict()["params"]["points"][1] == ["width_mm", 0]
    assert commands[0].fixed_points(["a", "b", "c", "d"])[0] == "a.start"
    fillet = commands[1].bind_curves(
        {segment.name: f"c{i}" for i, segment in enumerate(contour.segments)}
    )
    assert fillet.to_dict()["params"]["radius"] == "radius_mm"
