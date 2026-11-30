import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft.commands import BoxCommand
from forge.backend.solidcraft.translation import SolidCraftTranslator
from forge.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("dimensions", "corner"),
    [((60, 40, 10), (-30, -20, -5)), ((7, 3, 5), (-3.5, -1.5, -2.5))],
)
def test_box_translation(dimensions, corner) -> None:
    ir = Box(*dimensions).to_ir()
    translator = SolidCraftTranslator()
    commands = translator.translate(ModelIR((ir,)))
    assert [step.command for step in commands] == [
        BoxCommand(*dimensions, corner, "Box")
    ]
    assert translator.translate_shape(ir) == commands


def test_nested_placement() -> None:
    a = Box(10, 10, 5)
    b = Box(20, 20, 8).move(z=6.5)
    c = Box(10, 10, 5).move(z=13)
    root = (a + (b + c)).move(x=2)
    commands = SolidCraftTranslator().translate_shape(root.to_ir())
    assert [step.command.operation for step in commands] == ["new", "join", "join"]
    assert [step.command.body_name for step in commands] == ["Box", None, None]
    assert [step.command.corner for step in commands] == [
        (-3, -5, -2.5),
        (-8, -10, 2.5),
        (-3, -5, 10.5),
    ]


def test_reject_multiple_objects() -> None:
    box = ShapeIR(BoxIR(1, 2, 3))
    with pytest.raises(ForgeError) as caught:
        SolidCraftTranslator().translate(ModelIR((box, box)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


def test_composite_tool_is_not_flattened() -> None:
    a = Box(60, 40, 10)
    b = Box(20, 20, 20).move(x=-5)
    c = Box(20, 20, 20).move(x=5)
    plan = SolidCraftTranslator().translate_shape((a & (b + c)).to_ir())
    assert [step.command.operation for step in plan] == [
        "new",
        "new",
        "join",
        "intersect",
    ]
    assert [(step.target, step.tool) for step in plan] == [
        (None, None),
        (None, None),
        (1, None),
        (0, 2),
    ]
    assert plan[-1].bind(["A", "B", "B"]).to_dict() == {
        "command": "solid.combine",
        "params": {
            "operation": "intersect",
            "target": "A",
            "tools": ["B"],
            "keep_tools": False,
        },
    }
