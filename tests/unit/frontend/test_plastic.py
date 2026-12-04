"""The four plastic constructors retain a typed receiver operation."""

import pytest

from forge import Boss, Box, Faces, ForgeError, Lip, Parameter, Rest, SnapFit
from forge.ir.primitives3d.plastic import BossIR, PlasticIR


@pytest.mark.parametrize(
    "feature",
    [
        Boss(d=6, h=4, hole_d=2.5),
        Lip(width=1, height=2),
        Rest(width=8, height=3, length=10, along=(1, 0, 0)),
        SnapFit(
            length=15,
            thickness=1.5,
            width=6,
            catch_depth=1,
            catch_length=3,
            hook=(1, 0, 0),
        ),
    ],
)
@pytest.mark.verifies("VER-PLASTIC-RECEIVER", id="TEST-PLASTIC-RECEIVER")
def test_placed_plastic_retains_receiver(feature):
    """Given: Each production plastic feature and a named receiving plate.
    When: Apply the explicitly placed feature to that plate.
    Then: Neutral IR retains the exact receiver, position and body name.
    """
    plate = Box(50, 40, 8, name="Plate")
    result = plate + feature.at(0, 0, 4)
    intent = result.to_ir()
    assert isinstance(intent.geometry, PlasticIR)
    assert intent.geometry.source is plate.to_ir()
    assert intent.geometry.position == (0, 0, 4)
    assert intent.name == "Plate"


@pytest.mark.verifies("VER-PLASTIC-SYMBOLIC", id="TEST-PLASTIC-SYMBOLIC")
def test_symbolic_boss_dimension_and_literal_position():
    """Given: A symbolic boss height and a receiving plate.
    When: Construct and apply valid or invalid boss placements and dimensions.
    Then: Preserve the height expression and reject unsupported inputs.
    """
    height = Parameter("boss_height_mm", 4)
    plate = Box(50, 40, 8)
    boss = Boss(d=6, h=height, hole_d=2.5)
    intent = (plate + boss.at(0, 0, 4)).to_ir().geometry
    assert isinstance(intent, PlasticIR)
    assert isinstance(intent.feature, BossIR)
    assert intent.feature.height is height.ir
    with pytest.raises(ForgeError):
        boss.at(0, 0, height)
    with pytest.raises(ForgeError):
        plate + boss
    with pytest.raises(ForgeError):
        Boss(d=6, h=4, hole_d=6)


@pytest.mark.verifies("VER-PLASTIC-INNER-FLOOR", id="TEST-PLASTIC-INNER-FLOOR")
def test_boss_exact_inner_bottom_intent():
    """Given: A shell receiver and its explicit inner bottom face.
    When: Apply a face-relative boss with literal XY coordinates.
    Then: Preserve the support and reject a different receiver or feature.
    """
    tray = Box(50, 40, 20).shell(2, open=Faces.TOP)
    face = tray.face(Faces.INNER_BOTTOM)
    boss = Boss(d=6, h=4)
    placed = boss.on(face, x=10, y=-5)
    intent = (tray + placed).to_ir().geometry
    assert isinstance(intent, PlasticIR)
    assert intent.face is face
    assert intent.position == (10, -5, 0)
    assert intent.to_dict()["face"] == "inner_bottom"
    with pytest.raises(ForgeError):
        Box(50, 40, 20) + placed
    with pytest.raises(ForgeError):
        tray + Lip(width=1, height=2).on(face)
    with pytest.raises(ForgeError):
        tray + boss.on(tray.face(Faces.RIM_TOP))


@pytest.mark.parametrize(
    ("constructor", "kwargs", "code"),
    [
        (Boss, {"d": 0, "h": 4}, "INVALID_DIMENSION"),
        (Lip, {"width": 1, "height": float("inf")}, "INVALID_DIMENSION"),
        (Rest, {"width": True, "height": 3}, "INVALID_DIMENSION"),
        (
            SnapFit,
            {
                "length": 15,
                "thickness": -1,
                "width": 6,
                "catch_depth": 1,
                "catch_length": 3,
                "hook": (1, 0, 0),
            },
            "INVALID_DIMENSION",
        ),
        (
            SnapFit,
            {
                "length": 15,
                "thickness": 1.5,
                "width": 6,
                "catch_depth": 1,
                "catch_length": 15,
                "hook": (1, 0, 0),
            },
            "INVALID_PLASTIC_FEATURE",
        ),
        (
            SnapFit,
            {
                "length": 15,
                "thickness": 1.5,
                "width": 6,
                "catch_depth": 1,
                "catch_length": 3,
                "hook": (1, 0, 0),
                "direction": (1, 0, 0),
            },
            "INVALID_PLASTIC_FEATURE",
        ),
    ],
)
@pytest.mark.verifies("VER-PLASTIC-DIMENSIONS", id="TEST-PLASTIC-DIMENSIONS")
def test_invalid_plastic_dimensions(constructor, kwargs, code):
    """Given: A plastic feature with an invalid dimension or direction relation.
    When: Construct the feature before any native execution.
    Then: The exact model-definition diagnostic rejects the input.
    """
    with pytest.raises(ForgeError) as caught:
        constructor(**kwargs)
    assert caught.value.code == code
    assert caught.value.phase == "model_definition"
