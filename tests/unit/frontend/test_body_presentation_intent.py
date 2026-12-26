"""Direct validation of body material and appearance declarations."""

import pytest

from cbpf import Anchor, Box, ForgeError
from cbpf.ir.shape import Move3DIR, Position3DIR


@pytest.mark.parametrize("density", [0, -1, 1001, float("nan"), True])
@pytest.mark.verifies("VER-PRES-DENSITY", id="TEST-PRES-DENSITY")
def test_invalid_density(density):
    """Given: Five invalid material densities.
    When: Annotate a box with each density.
    Then: Reject each value with ForgeError.
    """
    with pytest.raises(ForgeError):
        Box(1, 1, 1).with_material("PETG", density_g_cm3=density)


@pytest.mark.parametrize("color", ["red", "#123", "#12345678", None])
@pytest.mark.verifies("VER-PRES-RGB", id="TEST-PRES-RGB")
def test_invalid_appearance(color):
    """Given: Four invalid explicit appearance values.
    When: Annotate a box with each value.
    Then: Reject each value with ForgeError.
    """
    with pytest.raises(ForgeError):
        Box(1, 1, 1).with_appearance(color)


@pytest.mark.verifies("VER-PRES-REPLACE", id="TEST-PRES-REPLACE")
def test_repeated_annotation_replaces_only_its_category():
    """Given: A box with an explicit appearance.
    When: Apply two different material annotations in sequence.
    Then: Keep the color and last material; leave the original unchanged.
    """
    original = Box(1, 1, 1).with_appearance("#112233")
    result = original.with_material("First", density_g_cm3=1).with_material(
        "Second", density_g_cm3=2
    )
    assert result.to_ir().appearance == "#112233"
    assert result.to_ir().material.name == "Second"
    assert original.to_ir().material is None


def test_literal_placement_retains_original_annotation_and_operation():
    """Given: A Box with material and explicit appearance.
    When: Move, replace its material and position its top at an absolute target.
    Then: Retain the exact source and avoid duplicating annotation fields.
    """
    source = (
        Box(20, 10, 4)
        .with_material("PETG", density_g_cm3=1.27)
        .with_appearance("#112233")
    )
    moved = source.move(x=5)
    assert isinstance(moved.to_ir().geometry, Move3DIR)
    assert moved.to_ir().geometry.source is source.to_ir()
    assert moved.to_ir().material is None
    assert moved.to_ir().appearance is None
    replaced = moved.with_material("PETG", density_g_cm3=1.5)
    placed = replaced.at(x=15, z=20, anchor=Anchor.TOP)
    operation = placed.to_ir().geometry
    assert isinstance(operation, Position3DIR)
    assert operation.source is replaced.to_ir()
    assert operation.target == (15, 0, 20)
    assert operation.anchor is Anchor.TOP
    assert placed.to_ir().center_position() == (15, 0, 18)
    assert placed.to_ir().material is None
    assert placed.to_ir().appearance is None
    assert source.to_ir().material.density_g_cm3 == 1.27
    assert source.to_ir().appearance == "#112233"
    assert replaced.to_ir().material.density_g_cm3 == 1.5
