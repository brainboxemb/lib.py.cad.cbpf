import itertools
import math

import pytest

from forge import Anchor, Axis, Box, Cylinder, ForgeError, Sphere, Vector


def test_all_named_anchors_and_compositions() -> None:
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
    with pytest.raises(ForgeError, match="same anchor axis") as caught:
        a + b
    assert caught.value.code == "INVALID_ANCHOR"
    assert caught.value.phase == "model_definition"


def test_absolute_placement_and_relative_move() -> None:
    box = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    placed = box.move(z=5).at(z=20)
    assert placed.to_ir().position == (0, 0, 20)
    assert placed.to_ir().center_position() == (0, 0, 25)
    assert placed.at(z=30).to_ir().center_position() == (0, 0, 35)
    assert placed.move(z=3).to_ir().center_position() == (0, 0, 28)
    assert box.to_ir().center_position() == (0, 0, 5)
    explicit = box.at(z=20, anchor=Anchor.CENTER)
    assert explicit.to_ir().center_position() == (0, 0, 20)
    assert explicit.to_ir().anchor is Anchor.BOTTOM
    assert explicit.at(z=20).to_ir().center_position() == (0, 0, 25)


def test_curved_bounds_after_orientation() -> None:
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
    with pytest.raises(ForgeError, match="named bounds anchor"):
        Box(1, 2, 3, anchor=value)


def test_invalid_absolute_placement() -> None:
    with pytest.raises(ForgeError, match="finite int or float"):
        Box(1, 2, 3).at(z=float("nan"))
    with pytest.raises(ForgeError, match="composites is deferred"):
        (Box(1, 2, 3) + Box(1, 2, 3)).at(z=2)
    with pytest.raises(ForgeError, match="finite int or float"):
        Box(1, 2, 3).at(Box(1, 2, 3))
