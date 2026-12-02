import pytest

from forge import Box, Circle2D, Direction, Faces, ForgeError, Sketch
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.shape import BooleanIR


def test_explicit_through_subtraction():
    plate = Box(60, 40, 10)
    with Sketch(plane=plate.face(Faces.TOP)) as sketch:
        Circle2D(d=8)
    tool = sketch.extrude(through_all=True)
    intent = (plate - tool).to_ir().geometry
    assert isinstance(intent, BooleanIR)
    assert intent.left is plate.to_ir()
    assert intent.right is tool.to_ir()
    plan = ShapeTranslator().translate_shape((plate - tool).to_ir())
    assert len(plan) == 2
    assert plan[1].target == 0
    assert plan[1].extrusion.command.through_all
    with pytest.raises(ForgeError, match="exact support"):
        plate + tool
    with pytest.raises(ForgeError, match="exact support"):
        Box(60, 40, 10) - tool
    with pytest.raises(ForgeError, match="exact Boolean source"):
        ShapeTranslator().translate_shape(tool.to_ir())


def test_through_requires_face_and_no_other_extent():
    plate = Box(60, 40, 10)
    with Sketch(plane=plate.top) as datum:
        Circle2D(d=8)
    with pytest.raises(ForgeError, match="requires a Face"):
        datum.extrude(through_all=True)
    with Sketch(plane=plate.face(Faces.TOP)) as face:
        Circle2D(d=8)
    with pytest.raises(ForgeError, match="without distance"):
        face.extrude(5, through_all=True)
    with pytest.raises(ForgeError, match="without distance"):
        face.extrude(through_all=True, dir=Direction.NEGATIVE)
