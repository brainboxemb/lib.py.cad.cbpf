"""Check source equivalence of the ordered scale transform chain."""

import pytest

from cbpf.forge import Forge
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import BodyRotateIR, Shape3DIR

SOURCE = """\
from cbpf import Anchor, Box, Parameter

x = Parameter("position", 10)
factor = Parameter("factor", 1.5)
stock = Box(6, 4, 6, anchor=Anchor.BOTTOM).move(x=x, y=3)
model = stock.scale((factor, 0.5, 2), origin=(2, -1, 1)).move(x=4, y=-2, z=3).rotate(z=30)
"""


@pytest.mark.verifies(
    "VER-SHAPE-SCALE-COMPOSITION-SOURCE", id="TEST-SCALE-COMPOSITION-SOURCE"
)
def test_scale_composition_file_and_memory(tmp_path):
    """Given: A public scale/move/rotate chain with inferred-unit parameters.
    When: Compile equivalent file and memory sources.
    Then: Preserve the chain and the affine authored origin.
    """
    path = tmp_path / "scale_chain.py"
    path.write_text(SOURCE, encoding="utf-8")
    forge = Forge()
    model = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    (shape,) = model.objects
    assert isinstance(shape, Shape3DIR) and isinstance(shape.geometry, BodyRotateIR)
    assert tuple(
        scalar_value(value) for value in shape.origin_coordinates()
    ) == pytest.approx((18, -1, 2))
    assert {p.name: p.unit for p in model.parameters} == {
        "position": "mm",
        "factor": "",
    }
