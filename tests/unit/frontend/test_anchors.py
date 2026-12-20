"""Frontend anchor combinations and absolute/relative placement intent."""

import itertools
import math

import pytest

from cbpf import Anchor, Axis, Box, Cylinder, ForgeError, Sphere, Vector
from cbpf.ir.shape import Move3DIR, Position3DIR


@pytest.mark.verifies("VER-BOX-ANCHOR-SELECTION", id="TEST-BOX-ANCHOR-SELECTION")
def test_all_named_anchors_and_compositions() -> None:
    """Enumerate all public bounds anchors.

    Given: A box of known dimensions and the 27 axis combinations.
    When: Compose the named anchors in every order and resolve box centers.
    Then: Names, directions and centers match the independent bounds formula.
    """
    assert len(Anchor) == 27
    assert {anchor.vector for anchor in Anchor} == set(
        itertools.product((-1, 0, 1), repeat=3)
    )
    assert Anchor.UP is Anchor.TOP
    assert Anchor.DOWN is Anchor.BOTTOM
    for anchor in Anchor:
        assert Anchor.CENTER + anchor is anchor
        assert anchor + Anchor.CENTER is anchor
        x, y, z = anchor.vector
        expected = (-30 * x, -20 * y, -5 * z)
        assert Box(60, 40, 10, anchor=anchor).to_ir().center_position() == expected
        parts = (
            Anchor.LEFT if x < 0 else Anchor.RIGHT if x > 0 else Anchor.CENTER,
            Anchor.FRONT if y < 0 else Anchor.BACK if y > 0 else Anchor.CENTER,
            Anchor.BOTTOM if z < 0 else Anchor.TOP if z > 0 else Anchor.CENTER,
        )
        for first, second, third in itertools.permutations(parts):
            assert first + second + third is anchor


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (Anchor.BOTTOM, Anchor.TOP),
        (Anchor.BOTTOM, Anchor.BOTTOM),
        (Anchor.LEFT, Anchor.RIGHT),
        (Anchor.FRONT, Anchor.BACK),
        (Anchor.FRONT_BOTTOM_LEFT, Anchor.LEFT),
    ],
)
def test_conflicting_anchors(a, b) -> None:
    """Reject duplicate or opposing anchor axes.

    Given: Two named anchors sharing an axis.
    When: Compose the anchors with addition.
    Then: An INVALID_ANCHOR model-definition diagnostic identifies the conflict.
    """
    with pytest.raises(ForgeError, match="same anchor axis") as caught:
        a + b
    assert caught.value.code == "INVALID_ANCHOR"
    assert caught.value.phase == "model_definition"


def test_absolute_placement_and_relative_move() -> None:
    """Distinguish absolute placement and relative movement.

    Given: A bottom-anchored box and a sequence of Z positions.
    When: Move, place and explicitly override the placement anchor.
    Then: The centers and persistent authored anchor match the requested positions.
    """
    box = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    moved = box.move(z=5)
    placed = moved.at(z=20)
    operation = placed.to_ir().geometry
    assert isinstance(operation, Position3DIR)
    assert operation.source is moved.to_ir()
    assert operation.target == (0, 0, 20)
    assert operation.anchor is None
    assert isinstance(moved.to_ir().geometry, Move3DIR)
    assert moved.to_ir().geometry.source is box.to_ir()
    assert placed.to_ir().origin_position() == (0, 0, 20)
    assert placed.to_ir().center_position() == (0, 0, 25)
    assert placed.at(z=30).to_ir().center_position() == (0, 0, 35)
    assert placed.move(z=3).to_ir().center_position() == (0, 0, 28)
    assert box.to_ir().center_position() == (0, 0, 5)
    explicit = box.at(z=20, anchor=Anchor.CENTER)
    assert explicit.to_ir().center_position() == (0, 0, 20)
    operation = explicit.to_ir().geometry
    assert isinstance(operation, Position3DIR)
    assert operation.anchor is Anchor.CENTER
    assert operation.source is box.to_ir()
    assert operation.source.anchor is Anchor.BOTTOM
    assert explicit.at(z=20).to_ir().center_position() == (0, 0, 25)


def test_curved_bounds_after_orientation() -> None:
    """Use oriented curved primitive bounds.

    Given: Horizontal and diagonal cylinders and a corner-anchored sphere.
    When: Resolve the authored bottom or corner anchors.
    Then: Centers match the analytic support extents.
    """
    horizontal = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
    assert horizontal.to_ir().center_position() == (0, 0, 5)
    cylinder = Cylinder(d=10, h=20, axis=Vector(1, 0, 1), anchor=Anchor.BOTTOM)
    assert cylinder.to_ir().center_position() == pytest.approx(
        (0, 0, 15 / math.sqrt(2))
    )
    sphere = Sphere(10, anchor=Anchor.FRONT_BOTTOM_LEFT)
    assert sphere.to_ir().center_position() == (10, 10, 10)


@pytest.mark.parametrize("value", ["not_an_anchor", "inner_bottom", (0, 0, 0)])
def test_invalid_anchor(value) -> None:
    """Reject unsupported anchor arguments.

    Given: A string or tuple that is not a named bounds anchor.
    When: Construct a Box with that anchor.
    Then: A ForgeError identifies the invalid named anchor.
    """
    with pytest.raises(ForgeError, match="named bounds anchor"):
        Box(1, 2, 3, anchor=value)


def test_invalid_absolute_placement() -> None:
    """Reject invalid or ambiguous absolute placement.

    Given: Nonfinite coordinates and explicit anchors on composite shapes.
    When: Request absolute placement through at().
    Then: Each unsupported input raises the specified diagnostic.
    """
    with pytest.raises(ForgeError, match="finite int or float"):
        Box(1, 2, 3).at(z=float("nan"))
    with pytest.raises(ForgeError, match="Explicit composite anchors"):
        (Box(1, 2, 3) + Box(1, 2, 3)).at(z=2, anchor=Anchor.TOP)
    with pytest.raises(ForgeError, match="Explicit composite anchors"):
        (Box(1, 2, 3) + Box(1, 2, 3)).at(anchor=Anchor.CENTER)
    with pytest.raises(ForgeError, match="finite int or float"):
        Box(1, 2, 3).at(Box(1, 2, 3))


def test_composite_inherits_authored_left_origin() -> None:
    """Preserve the authored left origin of composites.

    Given: Three positioned boxes and several Boolean compositions.
    When: Place and move their composite results.
    Then: Origins and offsets follow the left operand without mutating it.
    """
    a = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(3, 4, 5)
    b = Box(20, 20, 10).at(3, 4, 20)
    c = Box(10, 10, 10).at(3, 4, 30)
    for shape in (a + b, a - b, a & b, a + b + c, a + (b + c)):
        ir = shape.to_ir()
        assert ir.origin_position() == (3, 4, 5)
        placed = shape.at(10, 20, 30)
        assert placed.to_ir().origin_position() == (10, 20, 30)
        operation = placed.to_ir().geometry
        assert isinstance(operation, Position3DIR)
        assert operation.source is ir
        assert operation.target == (10, 20, 30)
        assert operation.displacement() == (7, 16, 25)
        assert placed.at(10, 20, 30).to_ir() is placed.to_ir()
        intermediate = placed.move(x=2, z=4)
        moved = intermediate.at(z=12)
        assert moved.to_ir().origin_position() == (0, 0, 12)
        operation = moved.to_ir().geometry
        assert isinstance(operation, Position3DIR)
        assert operation.source is intermediate.to_ir()
        assert operation.target == (0, 0, 12)
        assert operation.displacement() == (-12, -20, -22)
        assert ir.origin_position() == (3, 4, 5)
    assert (b + a).to_ir().origin_position() == (3, 4, 20)
    assert (a.move(z=2) + b).to_ir().origin_position() == (3, 4, 7)
    assert (a + b.move(z=2)).to_ir().origin_position() == (3, 4, 5)
