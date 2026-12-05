"""Text intent and exact native region selection."""

import pytest

from forge import Box, Direction, Faces, ForgeError, Parameter, Sketch, Text2D
from forge.backend.solidcraft.commands.sketch import SketchTextCommand
from forge.backend.solidcraft.text import observe_text, text_regions
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR
from forge.ir.profile_selection import PointProfileSelectionIR


def test_symbolic_text_intent():
    body = Box(60, 40, 10)
    with Sketch("Label", plane=body.face(Faces.TOP)) as sketch:
        Text2D("IO", height=Parameter("height_mm", 6)).move(x=-10, y=-3)
    result = body + sketch.extrude(1)
    model = ModelIR((result.to_ir(),))
    assert model.parameters[0].name == "height_mm"
    assert sketch.to_ir().entities[0].to_dict()["type"] == "text2d"
    ShapeTranslator().plan_model(model)


@pytest.mark.parametrize("text", ["", " ", "I\nO", "é"])
def test_invalid_text(text):
    with Sketch():
        with pytest.raises(ForgeError):
            Text2D(text)


def test_standalone_text_extrusion_rejected():
    with Sketch() as sketch:
        Text2D("IO")
    with pytest.raises(ForgeError):
        ShapeTranslator().plan_model(ModelIR((sketch.extrude(1).to_ir(),)))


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
    Then: Reject both using their existing caller-specific diagnostics.
    """
    with Sketch() as sketch:
        Text2D("IO")
    with pytest.raises(ForgeError, match="Text requires one entity") as error:
        SketchTranslator().translate(sketch.to_ir())
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    with pytest.raises(
        ForgeError, match="Text requires finite attached extrusion"
    ) as error:
        ExtrudeTranslator().translate(ExtrudeIR(sketch.to_ir(), 1))
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"


@pytest.mark.parametrize(
    "extent",
    [
        {"distance": None, "through_all": True},
        {"distance": 1, "direction": Direction.BOTH},
        {"distance": (-1, 1)},
        {"distance": 1, "profiles": PointProfileSelectionIR(((0, 0),))},
    ],
)
def test_attached_text_extrusion_rejects_unqualified_extent(extent):
    """Given: One supported face-attached text entity and an invalid extent.
    When: Translate its otherwise valid neutral extrusion intent.
    Then: Retain the explicit native text capability boundary.
    """
    plate = Box(60, 40, 10)
    with Sketch("Label", plane=plate.top) as sketch:
        Text2D("IO")
    intent = ExtrudeIR(sketch.to_ir(), **extent)
    with pytest.raises(
        ForgeError, match="Text requires finite attached extrusion"
    ) as caught:
        ExtrudeTranslator().translate(intent)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
