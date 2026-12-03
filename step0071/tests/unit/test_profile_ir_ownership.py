import pytest

from forge import Box, Hole, Plane
from forge.ir.primitives2d.circle import Circle2DIR
from forge.ir.primitives2d.profile import ProfileIR
from forge.ir.primitives2d.slot import StraightSlot2DIR
from forge.ir.primitives3d.hole import HoleIR
from forge.ir.shape import HoleIR as LegacyHoleIR
from forge.ir.sketch import Circle2DIR as LegacyCircle2DIR
from forge.ir.sketch import SketchIR


def test_profile_owners_preserve_identity_and_serialization():
    circle = Circle2DIR(8)
    slot = StraightSlot2DIR("center_point", (0, 0), (10, 0), 8)
    assert Circle2DIR is LegacyCircle2DIR
    assert isinstance(circle, ProfileIR)
    assert isinstance(slot, ProfileIR)
    sketch = SketchIR("profiles", Plane.XY, (circle, slot))
    assert sketch.to_dict()["entities"] == [circle.to_dict(), slot.to_dict()]
    with pytest.raises(TypeError):
        ProfileIR()


def test_target_dependent_primitive_keeps_receiver_and_type_identity():
    plate = Box(20, 20, 5)
    hole = (plate + Hole(d=4).on(plate.top)).to_ir().geometry
    assert HoleIR is LegacyHoleIR
    assert isinstance(hole, HoleIR)
    assert hole.source is plate.to_ir()
    assert hole.to_dict()["face"] == "top"
