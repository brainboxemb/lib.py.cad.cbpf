"""Hole placement, receiver identity, options and SolidCraft command translation."""

import pytest

from cbpf import (
    Box,
    CounterboreHole,
    CountersinkHole,
    ForgeError,
    Hole,
    Parameter,
    ThreadedHole,
    Vector,
    feature,
)
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir.model import ModelIR
from cbpf.ir.primitives3d.hole import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    HoleIR,
    HoleThreadIR,
)


@pytest.mark.parametrize("depth", [None, 4])
@pytest.mark.verifies("VER-DRILL-PLAN", id="TEST-DRILL-PLAN")
def test_native_hole_plan(depth):
    """Translate blind and through drilling into the correct SolidCraft command.

    Given: A named 60 x 40 x 10 mm plate and a 6 mm blind or through hole.
    When: Apply the hole and translate the model to SolidCraft commands.
    Then: Two commands retain the plate, normalize direction and include
          a 4 mm depth only for the blind hole.
    """
    body = Box(60, 40, 10, name="Plate")
    drilled = body + Hole(d=6, depth=depth, direction=Vector(0, 0, -2)).at(0, 0, 5)
    plan = ShapeTranslator().translate(ModelIR((drilled.to_ir(),)))
    assert len(plan) == 2
    params = {
        "position": [0, 0, 5],
        "direction": [0, 0, -1],
        "diameter": 6,
        "targets": ["Plate"],
    }
    if depth is not None:
        params["depth"] = 4
    assert plan[1].bind(["Plate"]).to_dict() == {
        "command": "solid.hole",
        "params": params,
    }
    assert drilled.name == "Plate"
    assert drilled.to_ir().geometry.source is body.to_ir()


@pytest.mark.verifies("VER-DRILL-PARAMETER", id="TEST-DRILL-PARAMETER")
def test_parameter_and_named_hole():
    """Retain the named feature and diameter expression.

    Given: A hole named mount with a 6 mm diameter parameter.
    When: Apply it to a box and create a three-copy linear pattern.
    Then: The command retains the feature name and bore_mm expression.
    """
    body = Box(60, 40, 10)
    with feature("mount") as mount:
        drilled = body + Hole(d=Parameter("bore_mm", 6), direction=Vector(0, 0, -1)).at(
            0, 0, 5
        )
    patterned = drilled.linear_pattern(feature=mount, count=3, spacing=15)
    model = ModelIR((patterned.to_ir(),))
    plan = ShapeTranslator().translate(model)
    assert model.parameters[0].name == "bore_mm"
    assert plan[1].named_feature == "mount"
    assert plan[1].bind(["Plate"]).to_dict()["params"]["diameter"] == "bore_mm"


@pytest.mark.verifies("VER-DRILL-PLACEMENT", id="TEST-DRILL-PLACEMENT")
def test_hole_requires_placement_but_direction_can_be_unresolved():
    """Require placement but allow inferred direction.

    Given: A 6 mm hole with no explicit direction.
    When: Apply it without placement, then at the top of a plate.
    Then: Unplaced application fails; the placed through-hole retains its
          target without a direction or depth field.
    """
    with pytest.raises(ForgeError):
        Box(60, 40, 10) + Hole(d=6)
    plate = Box(60, 40, 10)
    drilled = plate + Hole(d=6, through_all=True).at(0, 0, 5)
    plan = ShapeTranslator().translate(ModelIR((drilled.to_ir(),)))
    params = plan[1].bind(["Plate"]).to_dict()["params"]
    assert drilled.to_ir().geometry.direction is None
    assert "direction" not in params
    assert "depth" not in params
    assert params["targets"] == ["Plate"]


@pytest.mark.parametrize(
    ("hole", "expected"),
    [
        (
            CounterboreHole(
                d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
            ),
            {"type": "counterbore", "cb_diameter": 12, "cb_depth": 3},
        ),
        (
            CountersinkHole(d=6, countersink_d=12, direction=Vector(0, 0, -1)),
            {"type": "countersink", "cs_diameter": 12, "cs_angle": 90},
        ),
        (
            ThreadedHole(thread="M6", depth=8, direction=Vector(0, 0, -1)),
            {"thread": "M6", "hand": "right", "modeled": False, "depth": 8},
        ),
    ],
)
@pytest.mark.verifies("VER-DRILL-OPTIONS", id="TEST-DRILL-OPTIONS")
def test_native_hole_options(hole, expected):
    """Translate each recess and thread option.

    Given: A counterbore, countersink or standard cosmetic M6 hole.
    When: Place it on a box and translate the model.
    Then: The command contains the stated recess or thread options;
          the standard threaded hole omits an explicit diameter.
    """
    model = Box(60, 40, 10) + hole.at(0, 0, 5)
    plan = ShapeTranslator().translate(ModelIR((model.to_ir(),)))
    params = plan[1].bind(["Plate"]).to_dict()["params"]
    assert all(params[key] == value for key, value in expected.items())
    if isinstance(hole, ThreadedHole):
        assert "diameter" not in params


@pytest.mark.verifies("VER-DRILL-FACE-OWNER", id="TEST-DRILL-FACE-OWNER")
def test_face_hole_receiver_identity():
    """Reject a hole applied to a different face owner.

    Given: A 6 mm hole attached to the top of one plate.
    When: Translate the drilled plate and try applying the same hole elsewhere.
    Then: The plan retains the original plate identity and rejects another plate.
    """
    plate = Box(60, 40, 10)
    hole = Hole(d=6).on(plate.top, x=10, y=5)
    plan = ShapeTranslator().translate(ModelIR(((plate + hole).to_ir(),)))
    assert plan[1].hole_face is not None
    assert plan[1].hole_face.owner is plate.to_ir()
    with pytest.raises(ForgeError):
        Box(60, 40, 10) + hole


@pytest.mark.parametrize(
    ("option", "message"),
    [
        (CounterboreIR(6, 8), "Recess diameter must exceed drill diameter."),
        (CounterboreIR(12, 8), "Counterbore depth must be less than drill depth."),
        (CountersinkIR(6, 90), "Recess diameter must exceed drill diameter."),
        (HoleThreadIR("M6", depth=9), "Thread exceeds drill depth."),
    ],
)
def test_hole_option_applicability_preserves_diagnostic_order(option, message):
    """Given: A typed option that is invalid for a particular blind drill.
    When: Construct the receiver-dependent hole intent.
    Then: INVALID_HOLE is reported during model_definition with the stated message.
    """
    receiver = Box(60, 40, 10).to_ir()
    with pytest.raises(ForgeError) as caught:
        HoleIR(receiver, 6, 8, (0, 0, 5), (0, 0, -1), options=option)
    assert caught.value.code == "INVALID_HOLE"
    assert caught.value.phase == "model_definition"
    assert message in str(caught.value)


@pytest.mark.parametrize("option", [CounterboreIR(12, 8), HoleThreadIR("M6", depth=9)])
def test_hole_option_depth_not_limited_by_through_all(option):
    """Given: A typed option with a depth and an unbounded drill.
    When: Construct the through-all operation.
    Then: Retain the original option object and Depth.THROUGH_ALL.
    """
    receiver = Box(60, 40, 10).to_ir()
    intent = HoleIR(
        receiver, 6, Depth.THROUGH_ALL, (0, 0, 5), (0, 0, -1), options=option
    )
    assert intent.options is option
    assert intent.depth is Depth.THROUGH_ALL
