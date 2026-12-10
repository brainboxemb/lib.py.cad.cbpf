"""Validate authored straight and curved slot profiles."""

import pytest

from cbpf import (
    ForgeError,
    SlotArcCenter2D,
    SlotArcThreePoint2D,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
)


@pytest.mark.parametrize("sweep", [0, 360, 359])
def test_invalid_sweep(sweep):
    """Reject invalid curved-slot sweeps.

    Given: A center-defined slot with a sweep of 0, 360 or 359 degrees.
    When: Construct the profile.
    Then: ForgeError rejects the sweep.
    """
    with pytest.raises(ForgeError):
        SlotArcCenter2D((0, 0), (20, 0), 6, sweep=sweep)


def test_collinear_points():
    """Reject a three-point slot without a curved centerline.

    Given: Three collinear points and a slot width of 6 mm.
    When: Construct a three-point arc slot.
    Then: ForgeError rejects the geometry.
    """
    with pytest.raises(ForgeError):
        SlotArcThreePoint2D((0, 0), (10, 0), (20, 0), 6)


def test_end_direction():
    """Derive the sweep from the end direction.

    Given: A 20 mm start radius along X and an end direction along Y.
    When: Construct the center-defined slot and read its arc geometry.
    Then: Radius is 20 mm and sweep is 90 degrees.
    """
    slot = SlotArcCenter2D((0, 0), (20, 0), 6, end=(0, 10))
    assert slot.to_ir().arc_geometry() == pytest.approx((20, 90))


def test_major_clockwise_arc():
    """Retain the major arc selected by its through point.

    Given: Three points on a 20 mm radius selecting a 270-degree arc.
    When: Construct the slot and inspect its arc geometry.
    Then: Radius and sweep are 20 mm and 270 degrees.
    """
    slot = SlotArcThreePoint2D((20, 0), (-20, 0), (0, 20), 6)
    assert slot.to_ir().arc_geometry() == pytest.approx((20, 270))


def test_width_cannot_collapse_inner_radius():
    """Reject a slot width that collapses the inner arc.

    Given: A 20 mm centerline radius and 40 mm slot width.
    When: Construct a quarter-circle slot.
    Then: ForgeError rejects the collapsed inner radius.
    """
    with pytest.raises(ForgeError):
        SlotArcCenter2D((0, 0), (20, 0), 40, sweep=90)


@pytest.mark.parametrize(
    "constructor,p0,p1,width",
    [
        (SlotOverall2D, (0, 0), (8, 0), 8),
        (SlotCenterToCenter2D, (0, 0), (0, 0), 8),
        (SlotCenterPoint2D, (0, 0), (10, 0), 0),
    ],
)
def test_degenerate_slots(constructor, p0, p1, width):
    """Reject collapsed or zero-width straight slots.

    Given: An overall length equal to width, coincident centers, or zero width.
    When: Construct the selected slot profile.
    Then: ForgeError rejects each invalid profile.
    """
    with pytest.raises(ForgeError):
        constructor(p0, p1, width)
