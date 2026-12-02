"""Curved slot authored intent and translation."""

import pytest

from forge import ForgeError, Parameter, SlotArcCenter2D, SlotArcThreePoint2D
from forge.backend.solidcraft.translators.primitives2d.slot import CurvedSlotTranslator
from forge.ir.model import ModelIR


def test_symbolic_radius_and_sweep():
    slot = SlotArcCenter2D(
        (0, 0), (Parameter("radius_mm", 30), 0), Parameter("width_mm", 6),
        sweep=Parameter("angle_deg", 120),
    )
    model = ModelIR((slot.extrude(5).to_ir(),))
    assert {p.name for p in model.parameters} == {"radius_mm", "width_mm", "angle_deg"}
    cmd = CurvedSlotTranslator().translate(slot.to_ir()).to_dict()
    assert cmd["params"]["dimensions"] == {"radius": "radius_mm", "sweep": "angle_deg"}


@pytest.mark.parametrize("sweep", [0, 360, 359])
def test_invalid_sweep(sweep):
    with pytest.raises(ForgeError):
        SlotArcCenter2D((0, 0), (20, 0), 6, sweep=sweep)


def test_collinear_points():
    with pytest.raises(ForgeError):
        SlotArcThreePoint2D((0, 0), (10, 0), (20, 0), 6)


def test_end_direction():
    slot = SlotArcCenter2D((0, 0), (20, 0), 6, end=(0, 10))
    assert slot.to_ir().arc_geometry() == pytest.approx((20, 90))
