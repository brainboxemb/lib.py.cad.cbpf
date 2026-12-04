import pytest

from forge import Anchor, Box, Circle2D, Direction, Faces, ForgeError, Parameter, Sketch
from forge.backend.solidcraft.faces import NativeFace
from forge.backend.solidcraft.translators.datum import plan_cardinal_datum
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.shape import BooleanIR, Reference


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


def test_through_requires_cardinal_support_and_no_other_extent():
    plate = Box(60, 40, 10)
    with Sketch(plane=plate.origin) as datum:
        Circle2D(d=8)
    with pytest.raises(ForgeError, match="requires a Face or cardinal datum"):
        datum.extrude(through_all=True)
    with Sketch(plane=plate.face(Faces.TOP)) as face:
        Circle2D(d=8)
    with pytest.raises(ForgeError, match="without distance"):
        face.extrude(5, through_all=True)
    with pytest.raises(ForgeError, match="without distance"):
        face.extrude(through_all=True, dir=Direction.NEGATIVE)


@pytest.mark.parametrize("side,sign", [("top", 1), ("bottom", -1)])
def test_cardinal_datum_cut_preserves_ir_owner_and_native_plan(side, sign):
    height = Parameter("height_mm", 18)
    plate = Box(100, 80, height)
    with Sketch(plane=getattr(plate, side)) as sketch:
        Circle2D(d=8).move(x=12, y=9)
    tool = sketch.extrude(through_all=True)
    intent = (plate - tool).to_ir()
    assert isinstance(intent.geometry, BooleanIR)
    assert isinstance(sketch.to_ir().plane, Reference)
    assert sketch.to_ir().plane.owner is plate.to_ir()
    plan = ShapeTranslator().translate_shape(intent)
    assert len(plan) == 2
    assert plan[1].target == 0
    extrusion = plan[1].extrusion
    assert extrusion is not None and extrusion.command.through_all
    assert extrusion.datum is not None
    assert extrusion.datum.attach_face
    assert extrusion.datum.frame.point == (0, 0, sign * 9)
    assert extrusion.datum.frame.y == (0, sign, 0)
    with pytest.raises(ForgeError, match="exact support"):
        plate + tool
    with pytest.raises(ForgeError, match="exact support"):
        Box(100, 80, height) - tool


def test_translated_parametric_datum_has_authored_origin():
    height = Parameter("height_mm", 18)
    x = Parameter("x_mm", 13)
    plate = Box(100, 80, height, anchor=Anchor.BOTTOM).move(x=x, y=7)
    with Sketch(plane=plate.top) as sketch:
        Circle2D(d=8)
    plan = ShapeTranslator().translate_shape(
        (plate - sketch.extrude(through_all=True)).to_ir()
    )
    extrusion = plan[-1].extrusion
    assert extrusion is not None and extrusion.datum is not None
    datum = extrusion.datum
    assert not datum.attach_face
    assert datum.frame.point == (13, 7, 18)
    params = datum.sketch_command("Probe").to_dict()["params"]
    assert params["frame"] == "component"
    assert "x_mm" in params["plane"]["origin"][0]
    assert "height_mm" in params["plane"]["origin"][2]


def test_unqualified_moved_literal_support_is_not_frozen():
    plate = Box(100, 80, 18).move(x=13)
    with Sketch(plane=plate.top) as sketch:
        Circle2D(d=8)
    with pytest.raises(ForgeError, match="symbolic thickness"):
        ShapeTranslator().translate_shape(
            (plate - sketch.extrude(through_all=True)).to_ir()
        )


def test_cardinal_datum_refuses_mismatched_native_plane_and_frame():
    datum = plan_cardinal_datum(Box(100, 80, 18).top)
    valid = NativeFace("Plate", 1, (10, 5, 9), (0, 0, 1), True)
    datum.validate_support(valid)
    for invalid in (
        NativeFace("Plate", 1, (10, 5, 8), (0, 0, 1), True),
        NativeFace("Plate", 1, (10, 5, 9), (0, 0, -1), True),
        NativeFace("Plate", 1, (10, 5, 9), (0, 0, 1), False),
    ):
        with pytest.raises(ForgeError, match="does not certify"):
            datum.validate_support(invalid)
    with pytest.raises(ForgeError, match="differs from authored datum"):
        datum.validate_frame(
            {"origin": [1, 0, 9], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]}
        )
