"""Offline local-reference ownership and attachment intent contracts."""

import math

import pytest

from cbpf import Anchor, Axis, Box, Cylinder, ForgeError, Sphere, Vector
from cbpf.ir import AttachmentIR


def test_named_references_follow_original_cylinder_axis() -> None:
    """Distinguish local cylinder references from bounds anchors.

    Given: A translated X-axis cylinder and an X-axis cylinder with bottom anchor.
    When: Inspect named end frames and the anchored cylinder origin.
    Then: Ends follow the original axis, while the bounds anchor places the origin.
    """
    cylinder = Cylinder(d=10, h=20, axis=Axis.X).move(x=3)
    assert cylinder.bottom.frame().point == (-7, 0, 0)
    assert cylinder.bottom.frame().z == (-1, 0, 0)
    assert cylinder.top.frame().point == (13, 0, 0)
    # Anchor remains the world-bounds selector, not the named local reference.
    placed = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
    assert placed.bottom.frame().point == (-10, 0, 5)
    assert placed.origin.frame().point == (0, 0, 0)


def test_attachment_preserves_owner_and_rotates_references() -> None:
    """Mate exact references and retain immutable source frames.

    Given: A plate and a centered cylinder with independent local references.
    When: Attach bottom to right, then move, place and compose the result.
    Then: Exact owners, transformed frames and source frame are preserved.
    """
    box = Box(60, 40, 10)
    cyl = Cylinder(d=8, h=20)
    mounted = cyl.attach(box.right, cyl.bottom)
    intent = mounted.to_ir()
    assert isinstance(intent.geometry, AttachmentIR)
    assert intent.geometry.target.owner is box.to_ir()
    assert intent.geometry.child.owner is cyl.to_ir()
    assert mounted.bottom.frame().point == (30, 0, 0)
    assert mounted.bottom.frame().z == (-1, 0, 0)
    assert mounted.top.frame().point == (50, 0, 0)
    assert cyl.bottom.frame().point == (0, 0, -10)
    assert mounted.move(y=3).top.frame().point == (50, 3, 0)
    assert mounted.at(z=20).origin.frame().point == (0, 0, 20)
    assert mounted.at(z=20, anchor=Anchor.BOTTOM).center.frame().point == (0, 0, 24)
    assert (box + mounted).at(x=5).to_ir().origin_position() == (5, 0, 0)


def test_attachment_maps_noncenter_constructor_origin() -> None:
    """Preserve the noncenter constructor origin through attachment.

    Given: A bottom-anchored cylinder and a plate right reference.
    When: Attach the cylinder, then set its absolute X position.
    Then: Origin matches the support and subsequent end coordinates remain exact.
    """
    box = Box(60, 40, 10)
    cyl = Cylinder(d=8, h=20, anchor=Anchor.BOTTOM)
    mounted = cyl.attach(box.right, cyl.bottom)
    assert mounted.origin.frame().point == (30, 0, 0)
    assert mounted.at(x=7).origin.frame().point == (7, 0, 0)
    assert mounted.at(x=7).top.frame().point == (27, 0, 0)


def test_cartesian_box_mating_and_sphere() -> None:
    """Mate different primitive geometries to a Cartesian support.

    Given: A 60 × 40 × 10 plate, a 4 × 6 × 8 box and radius-3 sphere.
    When: Attach each child's bottom to the plate right reference.
    Then: Box dimensions permute to (8, 4, 6), and sphere center is (33, 0, 0).
    """
    parent = Box(60, 40, 10)
    child = Box(4, 6, 8)
    mounted = child.attach(parent.right, child.bottom)
    geometry = mounted.to_ir().primitive_geometry()
    assert (geometry.length, geometry.width, geometry.height) == (8, 4, 6)
    assert mounted.bottom.frame().point == (30, 0, 0)
    sphere = Sphere(3)
    mounted_sphere = sphere.attach(parent.right, sphere.bottom)
    assert mounted_sphere.center.frame().point == (33, 0, 0)


def test_diagonal_frame_mating() -> None:
    """Mate a diagonal cylinder and reject unsupported non-Cartesian box mating.

    Given: A diagonal parent cylinder, child cylinder and box.
    When: Attach the child cylinder and try attaching the box to the diagonal frame.
    Then: Cylinder end coordinates follow the diagonal; unsupported box mating fails.
    """
    parent = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
    child = Cylinder(d=6, h=10)
    mounted = child.attach(parent.top, child.bottom)
    assert mounted.bottom.frame().point == pytest.approx(parent.top.frame().point)
    assert mounted.top.frame().point == pytest.approx(
        (20 / math.sqrt(2), 20 / math.sqrt(2), 0)
    )
    box = Box(4, 6, 8)
    with pytest.raises(ForgeError, match="Non-Cartesian"):
        box.attach(parent.top, box.bottom)


@pytest.mark.verifies(
    "VER-SHAPE-REFERENCE-OWNER", id="TEST-SHAPE-REFERENCE-OWNER"
)
def test_reference_ownership_and_explicit_scope() -> None:
    """Keep attachment references tied to their exact immutable owner.

    Given: Two equal independent boxes, a composite and an attached result.
    When: Try foreign, stale, self, composite and repeated attachments; move an owner.
    Then: Invalid references fail and an earlier reference retains its original frame.
    """
    a, b = Box(10, 10, 10), Box(10, 10, 10)
    with pytest.raises(ForgeError, match="belong to this shape"):
        a.attach(b.top, b.bottom)
    with pytest.raises(ForgeError, match="belong to this shape"):
        a.move(x=1).attach(b.top, a.bottom)
    with pytest.raises(ForgeError, match="itself"):
        a.attach(a.top, a.bottom)
    composite = a + b
    assert composite.top.owner is composite.to_ir()
    with pytest.raises(ForgeError, match="Composite references"):
        composite.top.frame()
    mounted = a.attach(b.top, a.bottom)
    with pytest.raises(ForgeError, match="Reattachment"):
        mounted.attach(b.right, mounted.bottom)
    # Immutable snapshots: a later move does not rewrite a prior reference.
    assert b.top.frame().point == (0, 0, 5)
    assert b.move(z=20).top.frame().point == (0, 0, 25)
