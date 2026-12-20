"""Translate authored slot dimensions and placement to SolidCraft commands."""

import math

import pytest

from cbpf import (
    ForgeError,
    Parameter,
    Sketch,
    SlotArcCenter2D,
    SlotArcThreePoint2D,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
)
from cbpf.backend.solidcraft.translators.primitives2d.slot import (
    CurvedSlotTranslator,
    StraightSlotTranslator,
)
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.profile import Move2DIR


def test_symbolic_radius_and_sweep():
    """Retain symbolic curved-slot dimensions.

    Given: A center-defined arc slot with named radius, width and sweep.
    When: Build an extrusion model and translate the slot.
    Then: All three parameters are published and the command keeps the
          radius and sweep parameter names.
    """
    slot = SlotArcCenter2D(
        (0, 0),
        (Parameter("radius_mm", 30), 0),
        Parameter("width_mm", 6),
        sweep=Parameter("angle_deg", 120),
    )
    model = ModelIR((slot.extrude(5).to_ir(),))
    assert {p.name for p in model.parameters} == {"radius_mm", "width_mm", "angle_deg"}
    cmd = CurvedSlotTranslator().translate(slot.to_ir()).to_dict()
    assert cmd["params"]["dimensions"] == {"radius": "radius_mm", "sweep": "angle_deg"}


def test_symbolic_through_point_is_not_silently_baked():
    """Reject a symbolic three-point arc that cannot be translated.

    Given: A three-point slot with a named through-point height.
    When: Translate the profile to a SolidCraft command.
    Then: ForgeError identifies the backend translation phase.
    """
    slot = SlotArcThreePoint2D((20, 0), (0, Parameter("height_mm", 20)), (-20, 0), 6)
    with pytest.raises(ForgeError) as caught:
        CurvedSlotTranslator().translate(slot.to_ir())
    assert caught.value.phase == "backend_translation"


@pytest.mark.parametrize(
    "constructor,length",
    [(SlotCenterToCenter2D, 20), (SlotOverall2D, 20), (SlotCenterPoint2D, 40)],
)
def test_slot_measurement_roles(constructor, length):
    """Translate the length convention of each straight-slot constructor.

    Given: Three slot constructors with endpoints 20 mm apart and width 8.
    When: Translate the profile to a SolidCraft sketch command.
    Then: The dimensioned draw command has the expected length and locate flag.
    """
    profile = constructor((1, 2), (21, 2), 8)
    command = StraightSlotTranslator().translate(profile.to_ir()).to_dict()
    assert command["command"] == "sketch.draw.dimensioned"
    assert command["params"]["dimensions"]["length"] == length
    assert command["params"]["locate"] is True


def test_symbolic_straight_slot_keeps_endpoint_and_width_dependencies():
    """Retain the endpoint, height and width parameters of a straight slot.

    Given: An overall-length slot with three named dimension parameters.
    When: Build an extrusion model and translate its slot.
    Then: Both endpoint expressions and width are sent without auxiliary constraints.
    """
    end = Parameter("end_mm", 20)
    y = Parameter("y_mm", 10)
    width = Parameter("width_mm", 8)
    profile = SlotOverall2D((0, y), (end, y), width)
    model = ModelIR((profile.extrude(5).to_ir(),))
    assert {p.name for p in model.parameters} == {"end_mm", "y_mm", "width_mm"}
    command = StraightSlotTranslator().translate(profile.to_ir())
    request = command.to_dict()["params"]
    assert request["command"] == "sketch.slot.center_to_center"
    assert request["params"]["p0"] == list(command.p0)
    assert request["params"]["p1"] == list(command.p1)
    assert request["params"]["width"] == "width_mm"
    for point in (command.p0, command.p1):
        assert all(isinstance(value, str) for value in point)
        assert "end_mm" in point[0] and "width_mm" in point[0]
        assert "y_mm" in point[1]
    assert request["params"]["connect"] is False
    assert request["dimensions"] == {}
    assert request["locate"] is False
    assert command.finishing_constraints({}) == ()


def test_mixed_diagonal_slot_fixes_only_the_literal_cap():
    """Translate a diagonal slot with one fixed and one editable point.

    Given: A fixed origin and a named X coordinate for the other cap.
    When: Translate and bind the actual created cap identities.
    Then: The editable point stays symbolic and only the origin cap is fixed.
    """
    profile = SlotCenterToCenter2D((0, 0), (Parameter("x_mm", 20), 10), 8)
    command = StraightSlotTranslator().translate(profile.to_ir())
    assert command.p0 == (0, 0)
    assert command.p1 == ("x_mm", 10)
    assert command.dimensions == {"width": 8}
    (fix,) = command.finishing_constraints({"curves": ["l1", "a1", "l2", "a2"]})
    assert fix.to_dict() == {
        "command": "sketch.constraint.fix",
        "params": {"entities": ["a2.center"], "fixed": True},
    }


@pytest.mark.parametrize("angle", [30, 45, 135])
def test_fixed_diagonal_symbolic_translation_preserves_native_dimensions(angle):
    """Translate diagonal slots with symbolic placement.

    Given: An 80 mm centerline at 30, 45 or 135 degrees and named X/Y offsets.
    When: Collect and translate the slot using the authored position.
    Then: The two point expressions drive placement and the fixed width is
          dimensioned without additional angle or location commands.
    """
    x = Parameter("x_mm", 100)
    y = Parameter("y_mm", 120)
    end = (80 * math.cos(math.radians(angle)), 80 * math.sin(math.radians(angle)))
    with Sketch() as sketch:
        SlotCenterToCenter2D((0, 0), end, 24).move(x=x, y=y)
    sketch_ir = sketch.to_ir()
    move = sketch_ir.entity_source(0)
    assert isinstance(move, Move2DIR)
    assert move.offset == (x.ir, y.ir)
    intent = sketch_ir.entity_geometry(0)
    assert intent.p0 == (0, 0)
    assert intent.p1 == end
    command = StraightSlotTranslator().translate(intent)
    assert command.p0 == ("x_mm", "y_mm")
    assert command.p1 == (f"({end[0]} mm + x_mm)", f"({end[1]} mm + y_mm)")
    assert command.dimensions == {"width": 24}
    assert command.to_dict()["params"]["locate"] is False
    assert command.finishing_constraints({}) == ()


def test_mixed_overall_slot_derives_both_cap_centers():
    """Retain the fixed outer endpoint of an editable horizontal slot.

    Given: A fixed point and one parameter-driven X coordinate at Y=12.
    When: Translate the profile.
    Then: Both cap centers depend on the signed direction and half width,
          without a separate placement or length command.
    """
    end = Parameter("end_mm", 30)
    profile = SlotOverall2D((10, 12), (end, 12), 8)
    command = StraightSlotTranslator().translate(profile.to_ir())
    request = command.to_dict()["params"]
    assert request["command"] == "sketch.slot.center_to_center"
    assert command.dimensions == {"width": 8}
    assert request["locate"] is False
    assert "end_mm" in command.p0[0] and "end_mm" in command.p1[0]
    assert command.finishing_constraints({}) == ()
