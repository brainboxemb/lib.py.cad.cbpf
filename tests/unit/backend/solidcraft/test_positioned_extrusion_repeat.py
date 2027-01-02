"""Plan positioned applied extrusion repeat sources at the IR boundary."""

import pytest

from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.mirror import FeatureMirrorCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, Circle2DIR, ExtrudeIR, Shape3DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR, FeatureMirrorIR
from cbpf.shared.geometry import Plane


@pytest.mark.verifies(
    "VER-EXTRUDE-POSITIONED-REPEAT-PLAN", id="TEST-EXTRUDE-POSITIONED-REPEAT-PLAN"
)
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("positioned_sketch", [False, True])
def test_positioned_applied_extrusion_mirror(operation, positioned_sketch):
    """Given: A finite extrusion at an editable offset from XZ.
    When: Apply it to stock and mirror the applied operation.
    Then: The mirror selects the extrusion itself, not a Combine.
    """
    stock = Shape3DIR(BoxIR(40, 60, 40), name="Stock")
    offset = ParameterIR("offset_mm", LiteralIR(12), "mm")
    length = ParameterIR("length_mm", LiteralIR(5), "mm")
    sketch = SketchIR(
        "Detail",
        Plane.XZ,
        (Circle2DIR(4, (-20, 0)),),
        offset=offset if positioned_sketch else 0,
    )
    tool = Shape3DIR(
        ExtrudeIR(sketch, length, start_offset=0 if positioned_sketch else offset)
    )
    applied = Shape3DIR(BooleanIR(stock, tool, operation))
    mirror = Shape3DIR(FeatureMirrorIR(applied, Plane.XZ, (0,)))
    plan = ShapeTranslator().translate_shape(mirror)
    assert len(plan) == 3
    step = plan[1]
    assert isinstance(step.command, ExtrudeCommand)
    assert step.target == 0 and step.tool is None
    assert step.command.operation == operation
    assert step.command.distance == "length_mm"
    assert step.extrusion is not None
    assert step.extrusion.from_plane is None
    if positioned_sketch:
        assert step.extrusion.sketch.offset == offset
    else:
        assert step.command.start_offset == "offset_mm"
    assert isinstance(plan[2].command, FeatureMirrorCommand)
    assert plan[2].target == 1
    assert plan[2].command.feature_sources == (1,)
