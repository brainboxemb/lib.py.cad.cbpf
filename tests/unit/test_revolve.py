"""Neutral revolve intent, owner-local offsets and applied source identity."""

import pytest

from cbpf import Axis, AxisLine, Box, ForgeError, Parameter, Plane, Rectangle2D, Sketch
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.references.axis_line import AxisLine as OwnedAxisLine
from cbpf.ir.model import ModelIR
from cbpf.ir.revolve import RevolveIR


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


def test_legacy_revolve_history_indices_follow_cuts_before_joins():
    """Given: A direct authored revolve join after an earlier Boolean cut.
    When: Select either exact applied operation for a pattern.
    Then: Preserve the legacy cuts-first indices, not chronological offsets.
    """
    base = Box(80, 10, 80)
    cutter = Box(6, 20, 6).move(x=-20)
    cut = base - cutter
    with Sketch() as sketch:
        Rectangle2D(10, 4).move(x=5, y=2)
    tool = sketch.revolve(axis=Axis.X)
    joined = cut + tool
    intent = joined.to_ir()
    assert intent.geometry.is_direct_revolve_join()
    assert not (cut + tool.move(x=1)).to_ir().geometry.is_direct_revolve_join()
    assert not (cut + tool.rename("Tool")).to_ir().geometry.is_direct_revolve_join()
    history = intent.pattern_history()
    assert len(history) == 2
    assert history[0] is cut.to_ir()
    assert history[1] is intent
    for source, expected, target in ((cutter, 0, cut), (tool, 1, joined)):
        pattern = joined.linear_pattern(source, count=2, spacing=20).to_ir().geometry
        assert pattern.source_step == expected
        assert pattern.feature_source() is target.to_ir()
        assert "operation_ref" not in pattern.to_dict()


def test_public_axis_line_is_the_reference_owner():
    """The public facade exports the actual implementation class.

    Given: The public AxisLine and its relocated implementation.
    When: Compare the two class objects.
    Then: Both imports refer to the same class.
    """
    assert AxisLine is OwnedAxisLine
