"""Compile associated Scale pivots independently of backend execution."""

import pytest

from cbpf.forge import Forge
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import BodyRotateIR, ScaleIR, Shape3DIR
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.scale_pivot import ScalePivot

SOURCE = """\
from cbpf import Anchor, Box, Parameter, ScalePivot

length = Parameter("length_mm", 6)
position = Parameter("position_mm", 10)
factor = Parameter("factor_n", 0.5)
angle = Parameter("angle_deg", 30)
stock = Box(length, 4, 8, anchor=Anchor.FRONT_BOTTOM_LEFT).move(x=position)
corner = stock.scale(factor, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT))
center = corner.scale((2, 1, 1), origin=ScalePivot.center())
model = center.rotate(z=angle)
"""


@pytest.mark.verifies(
    "VER-SHAPE-ASSOCIATIVE-SCALE-SOURCE", id="TEST-ASSOCIATIVE-SCALE-SOURCE"
)
def test_associative_scale_file_and_memory(tmp_path):
    """Given: A parameterized corner and center scale followed by rotation.
    When: Compile equivalent file and memory sources.
    Then: Preserve selectors, exact authored origin and parameter roles.
    """
    path = tmp_path / "associated_scale.py"
    path.write_text(SOURCE, encoding="utf-8")
    forge = Forge()
    model = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    (shape,) = model.objects
    assert isinstance(shape, Shape3DIR) and isinstance(shape.geometry, BodyRotateIR)
    center = shape.geometry.source.geometry
    assert isinstance(center, ScaleIR) and center.origin == ScalePivot.center()
    corner = center.source.geometry
    assert isinstance(corner, ScaleIR)
    assert corner.origin == ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
    assert center.to_dict()["origin"] == {"type": "center"}
    assert corner.to_dict()["origin"] == {
        "type": "vertex",
        "anchor": "back_top_right",
    }
    assert tuple(map(scalar_value, shape.origin_coordinates())) == pytest.approx(
        (11.5, 2, 4)
    )
    assert {p.name: p.unit for p in model.parameters} == {
        "length_mm": "mm",
        "position_mm": "mm",
        "factor_n": "",
        "angle_deg": "deg",
    }
