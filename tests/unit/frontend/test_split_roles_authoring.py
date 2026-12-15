"""Verify side access without premature material registration."""

import pytest

from cbpf import Box, Faces, ForgeError, Keep, Parameter, Plane
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.frontend.features.feature import feature
from cbpf.ir.shape import SplitSideIR, split_history


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-INTENT", id="TEST-SPLIT-ROLE-AUTHOR")
@pytest.mark.parametrize("reverse", [False, True])
def test_side_views_and_moves(reverse):
    """Given: A complete partition and an independent witness.
    When: Read both views and move the sides in either order.
    Then: Consume each side exactly once and keep the sibling current.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        parts = stock.split(Plane.YZ)
        positive, negative = parts.positive, parts.negative
        assert parts.positive is positive and parts.negative is negative
        assert tuple(roots.values()) == (witness, parts)
        assert positive.to_ir().geometry.producer is parts.to_ir()
        assert negative.to_ir().geometry.producer is parts.to_ir()
        first, sibling = (negative, positive) if reverse else (positive, negative)
        distance = Parameter("move_mm", 15, unit="mm")
        moved = first.move(y=distance)
        assert tuple(roots.values()) == (witness, sibling, moved)
        assert isinstance(split_history(moved.to_ir()), SplitSideIR)
        assert moved.to_ir().geometry.source is first.to_ir()
        assert parts.positive is positive and parts.negative is negative
        second = sibling.move(x=-3)
        assert tuple(roots.values()) == (witness, moved, second)
        before = tuple(roots.values())
        for operation in (
            lambda: first.move(z=1),
            lambda: sibling.move(z=1),
            lambda: parts.move(z=1),
            lambda: moved.rotate(z=10),
            lambda: moved.face(Faces.TOP),
            lambda: moved - witness,
            lambda: witness - moved,
        ):
            with pytest.raises(ForgeError):
                operation()
            assert tuple(roots.values()) == before


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-INTENT", id="TEST-SPLIT-ROLE-ATOMIC")
def test_side_activation_is_atomic():
    """Given: An unconsumed partition and its read-only view.
    When: Attempt invalid offsets, feature capture or foreign owner use.
    Then: Leave the aggregate and unrelated roots unchanged.
    """
    with collect_roots() as roots:
        parts = Box(20, 8, 6).split(Plane.YZ)
        positive = parts.positive
        before = tuple(roots.values())
        with pytest.raises(ForgeError):
            positive.move(x=float("nan"))
        assert tuple(roots.values()) == before
        with pytest.raises(ForgeError), feature("Invalid"):
            positive.move(x=3)
        assert tuple(roots.values()) == before
        with collect_component() as local:
            marker = Box(2, 2, 2)
            with pytest.raises(ForgeError):
                parts.negative
            with pytest.raises(ForgeError):
                positive.move(x=3)
            assert tuple(local.values()) == (marker,)
        assert tuple(roots.values()) == before
        assert positive.move() is positive
        assert set(roots.values()) == {positive, parts.negative}
        with pytest.raises(ForgeError):
            Box(2, 2, 2).split(Plane.YZ, keep=Keep.POSITIVE).positive
