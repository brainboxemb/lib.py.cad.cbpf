"""Translate public attachment intent into independent body and join commands."""

from cbpf import Anchor, Box, Cylinder, Parameter
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR


def test_attachment_axis_and_native_binding() -> None:
    """Bind a cylinder attachment as a directed join.
    
    Given: A 60 x 40 x 10 mm box and an 8 mm diameter, 20 mm long cylinder.
    When: Attach the cylinder bottom to the box right face and translate the join.
    Then: The command starts at (30, 0, 0), points along X and targets Observed.
    """
    box = Box(60, 40, 10)
    cyl = Cylinder(d=8, h=20)
    mounted = cyl.attach(box.right, cyl.bottom)
    plan = ShapeTranslator().translate_shape((box + mounted).to_ir())
    assert len(plan) == 2
    assert plan[1].target == 0
    assert plan[1].bind(["Observed"]).to_dict() == {
        "command": "solid.cylinder",
        "params": {
            "diameter": 8,
            "height": 20,
            "base": [30, 0, 0],
            "axis": [1, 0, 0],
            "operation": "join",
            "targets": ["Observed"],
        },
    }


def test_native_attachment_keeps_nonconsuming_support_and_symbolic_offset():
    """Retain the support and independent attached body.
    
    Given: Two boxes, an editable support height and editable attachment offset.
    When: Place the smaller box on the support and plan the model.
    Then: Both roots survive; alignment refers to the original faces and the
          offset remains offset_mm.
    """
    target = Box(40, 30, Parameter("height_mm", 10), anchor=Anchor.BOTTOM)
    child = Box(8, 6, 5)
    placed = child.on(target.top, x=Parameter("offset_mm", 2))
    model = ModelIR((target.to_ir(), placed.to_ir()))
    plan, roots = ShapeTranslator().plan_model(model)
    assert roots == (0, 3)
    assert isinstance(plan[2].command, AlignCommand)
    assert plan[2].target == 1
    assert plan[2].tool is None
    assert plan[2].attachment.support == 0
    assert plan[2].attachment.target_face.owner is target.to_ir()
    assert plan[2].attachment.child_face.owner is child.to_ir()
    assert plan[3].command.offset == ("offset_mm", 0, 0)
    assert {parameter.name for parameter in model.parameters} == {
        "height_mm",
        "offset_mm",
    }
