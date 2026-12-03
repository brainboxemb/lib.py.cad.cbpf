"""Neutral slot intent and native measurement conventions."""

import math

import pytest

from forge import (
    ForgeError,
    Parameter,
    Sketch,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
)
from forge.backend.solidcraft.translators.primitives2d.slot import (
    StraightSlotTranslator,
)
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    "constructor,length",
    [(SlotCenterToCenter2D, 20), (SlotOverall2D, 20), (SlotCenterPoint2D, 40)],
)
def test_slot_measurement_roles(constructor, length):
    profile = constructor((1, 2), (21, 2), 8)
    command = StraightSlotTranslator().translate(profile.to_ir()).to_dict()
    assert command["command"] == "sketch.draw.dimensioned"
    assert command["params"]["dimensions"]["length"] == length
    assert command["params"]["locate"] is True


def test_symbolic_straight_slot_keeps_endpoint_and_width_dependencies():
    end = Parameter("end_mm", 20)
    y = Parameter("y_mm", 10)
    width = Parameter("width_mm", 8)
    profile = SlotOverall2D((0, y), (end, y), width)
    model = ModelIR((profile.extrude(5).to_ir(),))
    assert {p.name for p in model.parameters} == {"end_mm", "y_mm", "width_mm"}
    command = StraightSlotTranslator().translate(profile.to_ir())
    assert command.axis == "horizontal"
    assert command.midpoint is not None
    assert command.to_dict()["params"]["params"]["width"] == "width_mm"
    assert "end_mm" in command.length
    assert "y_mm" in command.midpoint[1]


def test_symbolic_diagonal_slot_fails_as_backend_limit():
    profile = SlotCenterToCenter2D((0, 0), (Parameter("x_mm", 20), 10), 8)
    with pytest.raises(ForgeError) as caught:
        StraightSlotTranslator().translate(profile.to_ir())
    assert caught.value.phase == "backend_translation"


@pytest.mark.parametrize(
    "constructor,p0,p1,width",
    [
        (SlotOverall2D, (0, 0), (8, 0), 8),
        (SlotCenterToCenter2D, (0, 0), (0, 0), 8),
        (SlotCenterPoint2D, (0, 0), (10, 0), 0),
    ],
)
def test_degenerate_slots(constructor, p0, p1, width):
    with pytest.raises(ForgeError):
        constructor(p0, p1, width)


@pytest.mark.parametrize("angle", [30, 45, 135])
def test_fixed_diagonal_symbolic_translation_preserves_native_dimensions(angle):
    x = Parameter("x_mm", 100)
    y = Parameter("y_mm", 120)
    end = (80 * math.cos(math.radians(angle)), 80 * math.sin(math.radians(angle)))
    with Sketch() as sketch:
        SlotCenterToCenter2D((0, 0), end, 24).move(x=x, y=y)
    intent = sketch.to_ir().entities[0]
    assert intent.p0 == (0, 0)
    assert intent.p1 == end
    command = StraightSlotTranslator().translate(intent)
    assert command.length == pytest.approx(80)
    assert command.angle == pytest.approx(angle)
    assert command.to_dict()["params"]["dimensions"]["width"] == 24
    assert command.midpoint is not None
    assert "x_mm" in command.midpoint[0]
    assert "y_mm" in command.midpoint[1]
    constraints = command.finishing_constraints(
        {"centre_line": "l1", "middle": "p1"}
    )
    angular, horizontal, vertical = [item.to_dict() for item in constraints]
    assert angular["params"]["entities"] == ["l1", "x"]
    assert angular["params"]["type"] == "angle"
    assert angular["params"]["value"] == pytest.approx(angle)
    assert horizontal["params"]["type"] == "horizontal"
    assert vertical["params"]["type"] == "vertical"
