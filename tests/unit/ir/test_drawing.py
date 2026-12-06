"""Drawing values are validated independently of frontend and CAD."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, ShapeIR
from cbpf.ir.drawing import DrawingDimension, DrawingIR, DrawingNote, DrawingView
from cbpf.shared.diagnostics import ForgeError


def test_drawing_exact_root_identity():
    """Equal geometry cannot substitute for the declared occurrence identity."""
    first = ComponentIR("Plate", (ShapeIR(BoxIR(80, 50, 8)),))
    other = ComponentIR("Plate", (ShapeIR(BoxIR(80, 50, 8)),))
    drawing = DrawingIR(first, "Plate drawing")
    assert ModelIR((first,), drawings=(drawing,)).to_dict()["drawings"][0]["target"] == 0
    with pytest.raises(ForgeError, match="exact final root"):
        ModelIR((other,), drawings=(drawing,))


def test_drawing_duplicate_artifact_paths():
    first = ComponentIR("Plate", (ShapeIR(BoxIR(80, 50, 8)),))
    with pytest.raises(ForgeError, match="Duplicate drawing"):
        ModelIR((first,), drawings=(DrawingIR(first, "A B"), DrawingIR(first, "A-B")))


@pytest.mark.parametrize(
    "construct",
    [
        lambda: DrawingView(at=(0, float("inf"))),
        lambda: DrawingView(visual_style="unknown"),
        lambda: DrawingNote("", (0, 0)),
        lambda: DrawingDimension.faces("front", (0, 0, 0), (1, 0, 0), decimals=7),
        lambda: DrawingDimension.radial("side", (0, 0, 0)),
    ],
)
def test_invalid_drawing_value(construct):
    with pytest.raises(ForgeError, match="."):
        construct()
