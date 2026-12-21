"""Text intent and exact native region selection."""

import pytest

from cbpf import Box, Direction, Faces, ForgeError, Parameter, Plane, Sketch, Text2D
from cbpf.backend.solidcraft.commands.sketch import SketchTextCommand
from cbpf.backend.solidcraft.text import observe_text, text_regions
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.profile_selection import PointProfileSelectionIR


def test_symbolic_text_intent():
    body = Box(60, 40, 10)
    with Sketch("Label", plane=body.face(Faces.TOP)) as sketch:
        Text2D("IO", height=Parameter("height_mm", 6)).move(x=-10, y=-3)
    result = body + sketch.extrude(1)
    model = ModelIR((result.to_ir(),))
    assert model.parameters[0].name == "height_mm"
    source = sketch.to_ir().entity_source(0).to_dict()
    assert source["type"] == "move2d"
    assert source["offset"] == [-10, -3]
    assert sketch.to_ir().entity_geometry(0).to_dict()["type"] == "text2d"
    ShapeTranslator().plan_model(model)


@pytest.mark.parametrize("text", ["", " ", "I\nO", "é"])
def test_invalid_text(text):
    with Sketch():
        with pytest.raises(ForgeError):
            Text2D(text)


def test_standalone_text_extrusion_plan():
    with Sketch() as sketch:
        Text2D("IO")
    plan, roots = ShapeTranslator().plan_model(ModelIR((sketch.extrude(1).to_ir(),)))
    assert roots == (0,)
    assert len(plan) == 1
    assert plan[0].extrusion.independent_text
    assert plan[0].command.operation == "new"
    assert plan[0].target is None


@pytest.mark.parametrize("operation", ["move", "cut", "name", "material"])
def test_standalone_text_rejects_single_body_operations(operation):
    with Sketch() as sketch:
        Text2D("IO")
    if operation == "name":
        model = sketch.extrude(1, name="Letters")
    else:
        model = sketch.extrude(1)
        if operation == "move":
            model = model.move(x=10)
        elif operation == "cut":
            model = Box(50, 50, 10) - model
        else:
            model = model.with_material("Plastic", density_g_cm3=1.2)
    with pytest.raises(ForgeError):
        ShapeTranslator().plan_model(ModelIR((model.to_ir(),)))


def test_native_region_selection_excludes_counter():
    command = SketchTextCommand("IO", 6, "DejaVu Sans Bold", (0, 0))
    link, curves = observe_text(
        {
            "link": "j1",
            "curves": ["i", "o", "hole"],
            "created": {"curves": ["i", "o", "hole"]},
        }
    )
    sketch = {
        "links": [
            {
                "id": link,
                "kind": "text",
                "source": {"type": "text", "text": "IO", "font": "DejaVu Sans Bold"},
            }
        ],
        "profiles": [
            {"curves": ["i"], "holes": [], "area_mm2": 1},
            {"curves": ["o"], "holes": [["hole"]], "area_mm2": 3},
            {"curves": ["hole"], "holes": [], "area_mm2": 2},
        ],
    }
    assert text_regions(sketch, link, command, curves) == (("i",), ("o",))
    with pytest.raises(ForgeError):
        text_regions(sketch, link, command, curves | {"unexpected"})


def test_text_capability_retains_caller_specific_diagnostics():
    """Given: A standalone text sketch without attached support.
    When: Translate the sketch and a finite extrusion of it.
    Then: Only the explicitly enabled extrusion may translate the sketch.
    """
    with Sketch() as sketch:
        Text2D("IO")
    with pytest.raises(ForgeError, match="Text requires one entity") as error:
        SketchTranslator().translate(sketch.to_ir())
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert ExtrudeTranslator().translate(ExtrudeIR(sketch.to_ir(), 1)).independent_text
    commands = SketchTranslator().translate(sketch.to_ir(), allow_independent_text=True)
    assert isinstance(commands[1], SketchTextCommand)


@pytest.mark.parametrize(
    "extent",
    [
        {"distance": None, "through_all": True},
        {"distance": 1, "direction": Direction.BOTH},
        {"distance": (-1, 1)},
        {"distance": 1, "profiles": PointProfileSelectionIR(((0, 0),))},
    ],
)
@pytest.mark.parametrize("attached", [False, True])
def test_text_extrusion_rejects_unqualified_extent(extent, attached):
    """Given: An independent or face-attached text entity and an invalid extent.
    When: Construct and translate its extrusion intent.
    Then: Retain the explicit one-sided text extrusion boundary.
    """
    plate = Box(60, 40, 10)
    sketch_plane = plate.face(Faces.TOP) if attached else Plane.XY
    with Sketch("Label", plane=sketch_plane) as sketch:
        Text2D("IO")
    if not attached and extent.get("through_all"):
        with pytest.raises(ForgeError, match="Through-all requires a Face") as caught:
            ExtrudeIR(sketch.to_ir(), **extent)
        assert caught.value.code == "INVALID_EXTRUDE"
        assert caught.value.phase == "model_definition"
        return
    intent = ExtrudeIR(sketch.to_ir(), **extent)
    with pytest.raises(
        ForgeError, match="Text requires finite one-sided extrusion"
    ) as caught:
        ExtrudeTranslator().translate(intent)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
