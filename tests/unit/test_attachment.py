"""Legacy cross-boundary attachment command binding witness."""

from cbpf import Box, Cylinder
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator


def test_attachment_axis_and_native_binding() -> None:
    box = Box(60, 40, 10)
    cyl = Cylinder(d=8, h=20)
    mounted = cyl.attach(box.right, cyl.bottom)
    plan = ShapeTranslator().translate_shape((box + mounted).to_ir())
    assert len(plan) == 2
    assert plan[1].target == 0
    assert plan[1].bind(["Observed"]).to_dict() == {
        "command": "solid.cylinder",
        "params": {
            "diameter": 8,
            "height": 20,
            "base": [30, 0, 0],
            "axis": [1, 0, 0],
            "operation": "join",
            "targets": ["Observed"],
        },
    }
