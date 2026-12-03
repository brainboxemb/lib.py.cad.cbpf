import pytest

from forge import Anchor, Axis, Box, Cylinder, ForgeError
from forge.ir import AlignmentIR, AttachmentIR


def test_on_uses_local_bottom_and_surface_offsets() -> None:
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
    parent = Cylinder(d=20, h=30, axis=Axis.X).move(x=5)
    pin = Cylinder(d=4, h=10)
    result = pin.on(parent.top, x=2, y=3)
    assert result.bottom.frame().point == (20, 3, -2)
    assert result.top.frame().point == (30, 3, -2)


def test_align_preserves_tangents_and_orientation() -> None:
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
    a = Box(60, 40, 10)
    b = Box(20, 20, 20).move(y=7, z=2)
    aligned = b.align(a.right, b.left)
    assert aligned.left.frame().point == (30, 7, 2)
    assert aligned.left.frame().z == (-1, 0, 0)
    c = Box(10, 10, 10).move(x=5)
    assert c.align(a.top, c.top).center.frame().point == (5, 0, 0)


def test_invalid_placement_rejected() -> None:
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
