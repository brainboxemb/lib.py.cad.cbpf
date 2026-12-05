"""Neutral revolve intent, owner-local offsets and applied source identity."""

import pytest

from forge import Axis, AxisLine, Box, ForgeError, Parameter, Plane, Rectangle2D, Sketch
from forge.backend.solidcraft.commands.revolve import RevolveCommand
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.frontend.authoring import collect_roots
from forge.ir.model import ModelIR
from forge.ir.revolve import RevolveIR


@pytest.mark.verifies("VER-REVOLVE-INTENT", id="TEST-REVOLVE-INTENT")
def test_shifted_symbolic_revolve_preserves_units_and_roots():
    offset = Parameter("offset_mm", 5)
    angle = Parameter("angle_deg", 90)
    with collect_roots() as roots:
        with Sketch("Profile", plane=Plane.XZ, offset=offset) as sketch:
            Rectangle2D(10, 4).move(x=5, y=2)
        body = sketch.revolve(
            axis=AxisLine(Axis.X, origin=(0, -offset, 0)), angle=angle
        )
        assert list(roots.values()) == [body]
    model = ModelIR((body.to_ir(),))
    intent = body.to_ir().geometry
    assert isinstance(intent, RevolveIR)
    assert {p.name: p.unit for p in model.parameters} == {
        "offset_mm": "mm",
        "angle_deg": "deg",
    }
    plan = ShapeTranslator().translate(model)
    assert len(plan) == 1
    assert plan[0].revolution is not None
    command = plan[0].revolution.command.bind_sketch(7).to_dict()
    assert command["command"] == "solid.revolve"
    assert command["params"]["angle"] == "angle_deg"


@pytest.mark.verifies("VER-REVOLVE-INVALID", id="TEST-REVOLVE-INVALID")
def test_revolve_rejects_non_coplanar_and_ambiguous_intent():
    with Sketch(offset=5) as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    for axis in (Axis.X, Axis.Z, AxisLine(Axis.Z, origin=(0, 0, 5))):
        with pytest.raises(ForgeError):
            sketch.revolve(axis=axis)
    for angle in (0, -1, 361, True):
        with pytest.raises(ForgeError):
            sketch.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)), angle=angle)
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
        Rectangle2D(10, 4).move(x=20, y=2)
    with pytest.raises(ForgeError):
        sketch.revolve(axis=Axis.X)


@pytest.mark.parametrize("join", [False, True])
@pytest.mark.verifies("VER-REVOLVE-APPLIED-PLAN", id="TEST-REVOLVE-APPLIED-PLAN")
def test_direct_revolve_pattern_plans_one_applied_feature(join):
    body = Box(80, 10, 80, name="Base")
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    tool = sketch.revolve(axis=Axis.X)
    result = body + tool if join else body - tool
    model = result.linear_pattern(count=2, spacing=20, source=tool)
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    assert len(plan) == 3
    assert plan[1].revolution is not None
    assert plan[1].pattern_source
    assert plan[1].target == 0
    assert isinstance(plan[1].command, RevolveCommand)
    assert plan[1].command.operation == ("join" if join else "cut")
    assert plan[2].target == 1
