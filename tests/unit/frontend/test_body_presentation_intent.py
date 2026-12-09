"""Direct validation of body material and appearance declarations."""

import pytest

from cbpf import Box, ForgeError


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
    Then: Retain the color, keep only the last material and leave the original unchanged.
    """
    original = Box(1, 1, 1).with_appearance("#112233")
    result = original.with_material("First", density_g_cm3=1).with_material(
        "Second", density_g_cm3=2
    )
    assert result.to_ir().appearance == "#112233"
    assert result.to_ir().material.name == "Second"
    assert original.to_ir().material is None
