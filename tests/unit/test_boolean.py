import subprocess
import sys

import pytest

from cbpf import Box, ForgeError
from cbpf.frontend.bodies.shape import Shape
from cbpf.ir import BooleanIR, BoxIR, ShapeIR


@pytest.mark.verifies("VER-SHAPE-JOIN-INTENT", id="TEST-SHAPE-JOIN-INTENT")
def test_composite_preserves_order() -> None:
    """Given: Three independent Boxes.
    When: Join with both operators and alternate grouping.
    Then: The operands are unchanged and the new Shape preserves grouping.
    """
    a, b, c = Box(1, 2, 3), Box(2, 3, 4), Box(3, 4, 5)
    joined = a + b
    assert type(joined) is Shape
    assert joined.to_ir() == ShapeIR(BooleanIR(a.to_ir(), b.to_ir()))
    assert (a | b).to_ir() == joined.to_ir()
    assert a.to_ir() == ShapeIR(BoxIR(1, 2, 3))
    assert b.to_ir() == ShapeIR(BoxIR(2, 3, 4))
    assert c.to_ir() == ShapeIR(BoxIR(3, 4, 5))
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


@pytest.mark.verifies(
    "VER-SHAPE-CUT-INTERSECT-INTENT", id="TEST-SHAPE-CUT-INTERSECT-INTENT"
)
def test_ordered_cut_and_intersection() -> None:
    """Given: Three independent Boxes.
    When: Construct ordered cut and intersection expressions.
    Then: The operators, grouping and operand order are retained.
    """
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



def test_common_body_identity_in_fresh_process() -> None:
    """Given: The normal public modeling import in a new Python process.
    When: Construct and combine two primitive bodies.
    Then: The common body facade and the existing package export are identical.
    """
    script = """
from cbpf import *
from cbpf.frontend.bodies.shape import Shape
from cbpf.frontend.primitives3d import Shape as PrimitiveExport

body = Box(20, 20, 10)
tool = Cylinder(d=4, h=20)
result = body - tool
assert Shape is PrimitiveExport
assert isinstance(body, Shape)
assert type(result) is Shape
assert result.to_ir().geometry.left is body.to_ir()
assert result.to_ir().geometry.right is tool.to_ir()
"""
    subprocess.run([sys.executable, "-c", script], check=True)
