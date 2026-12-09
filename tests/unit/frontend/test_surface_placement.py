"""Offline public surface placement and alignment contracts."""

import pytest

from cbpf import Anchor, Axis, Box, Cylinder, ForgeError
from cbpf.ir import AlignmentIR, AttachmentIR


@pytest.mark.verifies("VER-SHAPE-PLACE-ON", id="TEST-SHAPE-PLACE-ON")
def test_on_uses_local_bottom_and_surface_offsets() -> None:
    """Place a bottom-anchored cylinder on the right face.

    Given: A 60 × 40 × 10 plate and a bottom-anchored 8 × 20 cylinder.
    When: Attach at surface offsets (4, 1), then move and place the result.
    Then: Exact owner, offsets and frame coordinates are retained; source is unchanged.
    """
    plate = Box(60, 40, 10)
    pin = Cylinder(d=8, h=20, anchor=Anchor.BOTTOM)
    result = pin.on(plate.right, x=4, y=1)
    geometry = result.to_ir().geometry
    assert isinstance(geometry, AttachmentIR)
    assert geometry.surface_offset == (4, 1)
    assert geometry.target.owner is plate.to_ir()
    assert result.bottom.frame().point == (30, 4, 1)
    assert result.origin.frame().point == (30, 4, 1)
    assert result.top.frame().point == (50, 4, 1)
    assert result.move(y=2).bottom.frame().point == (30, 6, 1)
    assert result.at(z=20).origin.frame().point == (0, 0, 20)
    assert pin.bottom.frame().point == (0, 0, 0)


def test_on_moved_and_rotated_target() -> None:
    """Use the moved cylinder's local top frame.

    Given: An X-axis parent cylinder moved 5 mm and a separate child pin.
    When: Place the pin on the parent top with local offsets (2, 3).
    Then: Child bottom and top are at (20, 3, -2) and (30, 3, -2).
    """
    parent = Cylinder(d=20, h=30, axis=Axis.X).move(x=5)
    pin = Cylinder(d=4, h=10)
    result = pin.on(parent.top, x=2, y=3)
    assert result.bottom.frame().point == (20, 3, -2)
    assert result.top.frame().point == (30, 3, -2)


def test_align_preserves_tangents_and_orientation() -> None:
    """Align parallel surfaces without changing tangential placement.

    Given: Two boxes with an offset child and parallel top references.
    When: Align the child top, then apply subsequent absolute and relative moves.
    Then: Exact owners, tangential coordinates, orientation and source geometry persist.
    """
    a = Box(60, 40, 10)
    b = Box(20, 40, 20).move(x=40, y=5)
    aligned = b.align(a.top, b.top)
    geometry = aligned.to_ir().geometry
    assert isinstance(geometry, AlignmentIR)
    assert geometry.target.owner is a.to_ir()
    assert geometry.child.owner is b.to_ir()
    assert aligned.center.frame().point == (40, 5, -5)
    assert aligned.top.frame().point == (40, 5, 5)
    assert aligned.top.frame().z == b.top.frame().z
    assert aligned.to_ir().primitive_geometry() == b.to_ir().primitive_geometry()
    assert aligned.at(x=1).origin.frame().point == (1, 0, 0)
    assert aligned.move(z=2).top.frame().point == (40, 5, 7)
    assert b.center.frame().point == (40, 5, 0)


def test_align_opposed_normals_and_noop() -> None:
    """Align opposed normals and already aligned planes.

    Given: Parallel right/left faces and a child already level with the target top.
    When: Align each child to the corresponding target surface.
    Then: The first keeps its left normal and tangents; the second does not move.
    """
    a = Box(60, 40, 10)
    b = Box(20, 20, 20).move(y=7, z=2)
    aligned = b.align(a.right, b.left)
    assert aligned.left.frame().point == (30, 7, 2)
    assert aligned.left.frame().z == (-1, 0, 0)
    c = Box(10, 10, 10).move(x=5)
    assert c.align(a.top, c.top).center.frame().point == (5, 0, 0)


def test_invalid_placement_rejected() -> None:
    """Reject invalid local surface intent and defer observed composite support.

    Given: Equal independent boxes, invalid references, nonfinite offsets and a composite.
    When: Request alignments and on placements with those references.
    Then: Invalid inputs fail; supported composite intent requires observed support.
    """
    a, b = Box(10, 10, 10), Box(10, 10, 10)
    with pytest.raises(ForgeError, match="parallel"):
        b.align(a.top, b.left)
    with pytest.raises(ForgeError, match="belong"):
        b.align(a.top, a.bottom)
    with pytest.raises(ForgeError, match="cardinal"):
        b.align(a.center, b.bottom)
    with pytest.raises(ForgeError, match="cardinal"):
        b.on(a.origin)
    with pytest.raises(ForgeError, match="finite"):
        b.on(a.top, x=float("inf"))
    composite = a + b
    placed = Box(5, 5, 5).on(composite.top)
    assert placed.to_ir().geometry.requires_observed_support
    with pytest.raises(ForgeError, match="Composite references"):
        placed.bottom.frame()
    with pytest.raises(ForgeError, match="Composite references"):
        b.on(composite.right)
