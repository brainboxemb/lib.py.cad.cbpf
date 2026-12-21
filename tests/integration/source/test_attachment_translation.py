"""Translate public attachment intent into independent body and join commands."""

import pytest

from cbpf import Anchor, Axis, Box, Cylinder, ForgeError, Hole, Parameter
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import AttachmentIR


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


def test_composite_join_preserves_exact_symbolic_support():
    """Given: A patterned cylinder and a child with symbolic dimensions.
    When: Attach to the composite top and plan the consuming join.
    Then: Preserve the exact observed support, offset and all three parameters.
    """
    plate = Cylinder(d=100, h=Parameter("thickness_mm", 10))
    hole = Hole(d=9).on(plate.top, x=35)
    patterned = (plate + hole).circular_pattern(hole, count=6, axis=Axis.Z)
    child = Cylinder(d=44, h=Parameter("height_mm", 16))
    mounted = child.on(patterned.top, x=Parameter("offset_mm", 0))
    attachment = mounted.to_ir().geometry
    assert isinstance(attachment, AttachmentIR)
    assert attachment.requires_observed_support
    assert attachment.target.owner is patterned.to_ir()
    model = ModelIR(((patterned + mounted).to_ir(),))
    plan, roots = ShapeTranslator().plan_model(model)
    (align_index,) = [
        index
        for index, step in enumerate(plan)
        if isinstance(step.command, AlignCommand)
    ]
    align = plan[align_index]
    assert align.attachment is not None
    assert align.attachment.target_face.owner is patterned.to_ir()
    assert align.attachment.target_face.local
    assert isinstance(plan[roots[0]].command, CombineCommand)
    assert plan[roots[0]].target == align.attachment.support
    assert plan[roots[0]].tool == align_index + 1
    assert plan[align_index + 1].command.offset == ("offset_mm", 0, 0)
    assert {parameter.name for parameter in model.parameters} == {
        "thickness_mm",
        "height_mm",
        "offset_mm",
    }


def test_composite_attachment_never_falls_back_to_numeric_geometry():
    """Given: A child on a composite support with an observed face requirement.
    When: Plan the child alone or with an unrelated join receiver.
    Then: Reject missing exact support instead of selecting numeric geometry.
    """
    target = Box(30, 30, 10) + Box(10, 10, 10)
    child = Box(5, 5, 5).on(target.top)
    with pytest.raises(ForgeError, match="exact live support"):
        ShapeTranslator().translate_shape(child.to_ir())
    with pytest.raises(ForgeError, match="exact join receiver"):
        ShapeTranslator().translate_shape((Box(30, 30, 10) + child).to_ir())
