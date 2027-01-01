"""Plan applied extrusions of patterned sketches at the neutral boundary."""

import pytest

from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, Circle2DIR, ExtrudeIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.profile_selection import PointProfileSelectionIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    LocalSourceIR,
    RectangularPatternIR,
    SketchMirrorIR,
)
from cbpf.shared.geometry import Direction, Plane


@pytest.mark.verifies("VER-EXTRUDE-PATTERNED-PLAN", id="TEST-EXTRUDE-PATTERNED-PLAN")
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "mirror"])
@pytest.mark.parametrize("explicit", [False, True])
def test_patterned_sketch_applies_to_receiver(operation, kind, explicit):
    """Given: A complete sketch with one seed and a sketch operation.
    When: Apply a finite extrusion to an existing stock.
    Then: Preserve the selection and exact receiver in one extrusion.
    """
    stock = Shape3DIR(BoxIR(60, 60, 30), name="Stock")
    length = ParameterIR("length_mm", LiteralIR(40), "mm")
    source = LocalSourceIR("entity", 0)
    patterns = {
        "linear": RectangularPatternIR(
            source, 3, 8, 1, None, (0, 1), None, "start", "start", False, False
        ),
        "rectangular": RectangularPatternIR(
            source, 2, 40, 2, 16, (1, 0), (0, 1), "start", "start", False, False
        ),
        "circular": CircularPatternIR(source, 4, (0, 0), 360, "start", False),
        "mirror": SketchMirrorIR(source, "X"),
    }
    sketch = SketchIR(
        "Profiles", Plane.XZ, (Circle2DIR(4, (-20, -8)),), (patterns[kind],)
    )
    selection = PointProfileSelectionIR(((-20, -8),)) if explicit else None
    tool = Shape3DIR(ExtrudeIR(sketch, length, Direction.BOTH, profiles=selection))
    body = Shape3DIR(BooleanIR(stock, tool, operation))
    plan, roots = ShapeTranslator().plan_model(ModelIR((body,)))
    assert roots == (1,) and len(plan) == 2
    step = plan[1]
    assert step.target == 0 and step.tool is None
    assert isinstance(step.command, ExtrudeCommand)
    params = step.command.bind("Stock", None).bind_sketch(7, ()).to_dict()["params"]
    assert params["operation"] == operation and params["direction"] == "symmetric"
    assert params["distance"] == "length_mm" and params["targets"] == ["Stock"]
    assert params["profiles"] == ([{"point": [-20, -8]}] if explicit else "all")
