from forge import Circle2D, Parameter, Rectangle2D, Sketch
from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.ir.extrude import ExtrudeIR
from forge.ir.model import ModelIR


def test_parametric_sketch_entity_move():
    offset = Parameter("offset_mm", 10)
    with Sketch("Plate") as sketch:
        Rectangle2D(60, 40)
        Circle2D(d=8).move(x=offset).move(y=5)
    intent = sketch.to_ir()
    assert ModelIR((intent,)).parameters[0].name == "offset_mm"
    assert SketchTranslator().translate(intent)[2].to_dict()["params"] == {
        "center": ["offset_mm", 5],
        "diameter": 8,
    }


def test_independent_rectangle_move_retains_corner_dependency():
    offset = Parameter("offset_mm", 10)
    shape = Rectangle2D(60, 40).move(x=offset).extrude(10)
    geometry = shape.to_ir().geometry
    assert isinstance(geometry, ExtrudeIR)
    plan = ExtrudeTranslator().translate(geometry)
    command = SketchTranslator().translate(plan.sketch)[1].to_dict()
    assert command["params"]["center"] == ["offset_mm", 0]
    assert command["params"]["corner"] == ["(offset_mm + 30 mm)", 20]
