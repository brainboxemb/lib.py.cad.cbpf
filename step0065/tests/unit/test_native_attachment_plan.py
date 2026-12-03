from forge import Anchor, Box, Parameter
from forge.backend.solidcraft.commands.align import AlignCommand
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


def test_native_attachment_keeps_nonconsuming_support_and_symbolic_offset():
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


def test_native_alignment_command_uses_structured_exact_frames():
    command = AlignCommand().bind("Child", None)
    command = command.bind_frames("observed_bottom", "Target", "observed_top")
    assert command.to_dict() == {
        "command": "solid.align",
        "params": {
            "bodies": ["Child"],
            "from_frame": {"face": "observed_bottom", "body": "Child"},
            "to_frame": {"face": "observed_top", "body": "Target"},
        },
    }
