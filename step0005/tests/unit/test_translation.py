import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft.commands import BoxCommand, Command
from forge.backend.solidcraft.translation import SolidCraftTranslator
from forge.ir import BoxIR, ModelIR
from forge.ir.shape import ShapeIR


@pytest.mark.parametrize(
    ("dimensions", "corner"),
    [
        ((60, 40, 10), (-30, -20, -5)),
        ((7, 3, 5), (-3.5, -1.5, -2.5)),
    ],
)
def test_box_translation(
    dimensions: tuple[float, float, float], corner: tuple[float, float, float]
) -> None:
    length, width, height = dimensions
    ir = Box(length, width, height).to_ir()
    assert isinstance(ir, BoxIR)
    translator = SolidCraftTranslator()
    commands = translator.translate(ModelIR((ir,)))
    assert commands == [BoxCommand(length, width, height, corner, "Box")]
    assert isinstance(commands[0], Command)
    assert translator.translate_shape(ir) == commands


def test_unsupported_shape() -> None:
    class OtherIR(ShapeIR):
        def to_dict(self) -> dict[str, object]:
            return {"type": "test-only"}

    with pytest.raises(ForgeError) as caught:
        SolidCraftTranslator().translate(ModelIR((OtherIR(),)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


def test_reject_multiple_objects_in_step0002() -> None:
    box = BoxIR(1, 2, 3)
    with pytest.raises(ForgeError) as caught:
        SolidCraftTranslator().translate(ModelIR((box, box)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
