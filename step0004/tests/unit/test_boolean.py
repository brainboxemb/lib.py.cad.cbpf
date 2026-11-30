import pytest

from forge import Box, ForgeError, Model
from forge.frontend.shapes.shape import BooleanShape
from forge.ir import BooleanIR, BoxIR, ModelIR


def test_join_preserves_order_and_operands() -> None:
    left = Box(60, 40, 10)
    right = Box(20, 10, 15)
    joined = left + right
    assert isinstance(joined, BooleanShape)
    assert joined.to_ir() == BooleanIR(BoxIR(60, 40, 10), BoxIR(20, 10, 15))
    assert Model(joined).to_ir() == ModelIR((joined.to_ir(),))
    assert (left | right).to_ir() == joined.to_ir()
    assert left.to_ir() == BoxIR(60, 40, 10)
    assert right.to_ir() == BoxIR(20, 10, 15)
    assert (right + left).to_ir() != joined.to_ir()


def test_nested_join_and_model_objects_are_distinct() -> None:
    a, b, c = Box(1, 2, 3), Box(2, 3, 4), Box(3, 4, 5)
    assert ((a + b) + c).to_ir() == BooleanIR(
        BooleanIR(a.to_ir(), b.to_ir()), c.to_ir()
    )
    assert (a + (b + c)).to_ir() == BooleanIR(
        a.to_ir(), BooleanIR(b.to_ir(), c.to_ir())
    )
    assert Model(a, b).to_ir() == ModelIR((a.to_ir(), b.to_ir()))


def test_invalid_operand_and_direct_ir() -> None:
    box = Box(1, 2, 3)
    with pytest.raises(TypeError):
        box + 1
    with pytest.raises(TypeError):
        box | 1
    with pytest.raises(TypeError):
        BooleanShape(box, 1)
    with pytest.raises(ForgeError, match="two ShapeIR"):
        BooleanIR(box.to_ir(), 1)
    with pytest.raises(ForgeError, match="join operation"):
        BooleanIR(box.to_ir(), box.to_ir(), "cut")
