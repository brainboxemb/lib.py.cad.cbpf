"""Plan applied extrusions of patterned sketches."""

import pytest

from cbpf import Axis, Box, Circle2D, Direction, Parameter, Plane, Sketch
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import ModelIR


@pytest.mark.verifies("VER-EXTRUDE-PATTERNED-PLAN", id="TEST-EXTRUDE-PATTERNED-PLAN")
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "mirror"])
@pytest.mark.parametrize("explicit", [False, True])
def test_patterned_sketch_applies_to_receiver(operation, kind, explicit):
    """Given: A complete sketch with one seed and a sketch operation.
    When: Apply a finite extrusion to an existing stock.
    Then: Preserve the selection and exact receiver in one extrusion.
    """
    stock = Box(60, 60, 30, name="Stock")
    length = Parameter("length_mm", 40)
    with Sketch("Profiles", plane=Plane.XZ) as sketch:
        seed = Circle2D(d=4).move(x=-20, y=-8)
        if kind == "linear":
            sketch.linear_pattern(seed, count=3, spacing=8, direction=Axis.Y)
        elif kind == "rectangular":
            sketch.rectangular_pattern(seed, count=(2, 2), spacing=(40, 16))
        elif kind == "circular":
            sketch.circular_pattern(seed, count=4)
        else:
            sketch.mirror(seed, Axis.X)
    tool = sketch.extrude(
        length, dir=Direction.BOTH, profiles=[(-20, -8)] if explicit else None
    )
    body = stock + tool if operation == "join" else stock - tool
    plan, roots = ShapeTranslator().plan_model(ModelIR((body.to_ir(),)))
    assert roots == (1,) and len(plan) == 2
    step = plan[1]
    assert step.target == 0 and step.tool is None
    assert isinstance(step.command, ExtrudeCommand)
    params = step.command.bind("Stock", None).bind_sketch(7, ()).to_dict()["params"]
    assert params["operation"] == operation and params["direction"] == "symmetric"
    assert params["distance"] == "length_mm" and params["targets"] == ["Stock"]
    assert params["profiles"] == ([{"point": [-20, -8]}] if explicit else "all")
