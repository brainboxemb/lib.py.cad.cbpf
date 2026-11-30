import pytest

from forge import ForgeError
from forge.backend.solidcraft.translation import translate
from forge.ir import BoxIR, ModelIR
from forge.ir.shape import ShapeIR


@pytest.mark.parametrize(
    ("dimensions", "corner"),
    [
        ((60, 40, 10), [-30, -20, 0]),
        ((7, 3, 5), [-3.5, -1.5, 0]),
    ],
)
def test_box_translation(dimensions, corner) -> None:
    length, width, height = dimensions
    model = ModelIR((BoxIR(length, width, height),))
    assert translate(model) == [
        {
            "command": "solid.box",
            "params": {
                "length": length,
                "width": width,
                "height": height,
                "corner": corner,
                "operation": "new",
                "body_name": "Box",
            },
        }
    ]


def test_unsupported_shape() -> None:
    class OtherIR(ShapeIR):
        def to_dict(self) -> dict[str, object]:
            return {"type": "test-only"}

    with pytest.raises(ForgeError) as caught:
        translate(ModelIR((OtherIR(),)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


def test_reject_multiple_objects_in_step0002() -> None:
    box = BoxIR(1, 2, 3)
    with pytest.raises(ForgeError) as caught:
        translate(ModelIR((box, box)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
