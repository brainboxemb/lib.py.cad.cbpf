"""Neutral slot intent and native measurement conventions."""

import pytest

from forge import (
    ForgeError,
    Parameter,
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
