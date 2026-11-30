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
    assert commands == [BoxCommand(*dimensions, corner, "Box")]
    assert translator.translate_shape(ir) == commands


def test_nested_placement() -> None:
    a = Box(10, 10, 5)
    b = Box(20, 20, 8).move(z=6.5)
    c = Box(10, 10, 5).move(z=13)
    root = (a + (b + c)).move(x=2)
    commands = SolidCraftTranslator().translate_shape(root.to_ir())
    assert [cmd.operation for cmd in commands] == ["new", "join", "join"]
    assert [cmd.body_name for cmd in commands] == ["Box", None, None]
    assert [cmd.corner for cmd in commands] == [
        (-3, -5, -2.5),
        (-8, -10, 2.5),
        (-3, -5, 10.5),
    ]


def test_reject_multiple_objects() -> None:
    box = ShapeIR(BoxIR(1, 2, 3))
    with pytest.raises(ForgeError) as caught:
        SolidCraftTranslator().translate(ModelIR((box, box)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
