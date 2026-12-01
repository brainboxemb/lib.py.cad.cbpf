import pytest

from forge import Box, ForgeError
from forge.frontend.primitives3d.shape import Shape
from forge.ir import BooleanIR, BoxIR, ShapeIR


def test_composite_preserves_order() -> None:
    a, b, c = Box(1, 2, 3), Box(2, 3, 4), Box(3, 4, 5)
    joined = a + b
    assert type(joined) is Shape
    assert joined.to_ir() == ShapeIR(BooleanIR(a.to_ir(), b.to_ir()))
    assert (a | b).to_ir() == joined.to_ir()
    assert a.to_ir() == ShapeIR(BoxIR(1, 2, 3))
    assert (a + b + c).to_ir() == ShapeIR(BooleanIR(joined.to_ir(), c.to_ir()))
    assert (a + (b + c)).to_ir() == ShapeIR(BooleanIR(a.to_ir(), (b + c).to_ir()))
    assert (b + a).to_ir() != joined.to_ir()


def test_invalid_operand_and_direct_ir() -> None:
    box = Box(1, 2, 3)
    with pytest.raises(TypeError):
        box + 1
    with pytest.raises(TypeError):
        box | 1
    with pytest.raises(ForgeError, match="two ShapeIR"):
        BooleanIR(box.to_ir(), 1)
    with pytest.raises(ForgeError, match="join, cut or intersect"):
        BooleanIR(box.to_ir(), box.to_ir(), "invalid")


def test_ordered_cut_and_intersection() -> None:
    a, b, c = Box(60, 40, 10), Box(20, 10, 20), Box(10, 10, 20)
    assert (a - b).to_ir() == ShapeIR(BooleanIR(a.to_ir(), b.to_ir(), "cut"))
    assert (a - b).to_ir() != (b - a).to_ir()
    assert (a & (b + c)).to_ir() == ShapeIR(
        BooleanIR(a.to_ir(), (b + c).to_ir(), "intersect")
    )
    assert ((a + b) - c).to_ir() != (a + (b - c)).to_ir()
    with pytest.raises(TypeError):
        a - 1
    with pytest.raises(TypeError):
        a & 1
