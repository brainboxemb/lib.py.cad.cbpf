import pytest

from forge import Circle2D, Direction, ForgeError, Rectangle2D, Sketch
from forge.ir.extrude import ExtrudeIR
from forge.ir.sketch import Boolean2DIR, Rectangle2DIR


@pytest.mark.parametrize(
    ("distance", "direction", "bounds"),
    [
        (40, None, (0, 40)),
        (-40, None, (-40, 0)),
        (40, Direction.NEGATIVE, (-40, 0)),
        (40, Direction.BOTH, (-20, 20)),
        ((-10, 30), None, (-10, 30)),
    ],
)
def test_extent_intent(distance, direction, bounds) -> None:
    result = Rectangle2D(60, 40).extrude(distance, dir=direction).to_ir()
    assert isinstance(result.geometry, ExtrudeIR)
    assert result.geometry.bounds() == bounds
    assert result.geometry.source == Rectangle2DIR(60, 40)


def test_preserve_source_and_symmetry() -> None:
    profile = Rectangle2D(60, 40) - Circle2D(d=20)
    a = profile.extrude((-20, 20)).to_ir().geometry
    b = profile.extrude(40, dir=Direction.BOTH).to_ir().geometry
    assert isinstance(a, ExtrudeIR) and isinstance(b, ExtrudeIR)
    assert a.bounds() == b.bounds()
    assert a != b
    assert isinstance(a.source, Boolean2DIR)
    assert a.source is profile.to_ir()


def test_explicit_sketch() -> None:
    with Sketch("Plate") as sketch:
        Rectangle2D(60, 40)
        Circle2D(d=20)
    geometry = sketch.extrude(40).to_ir().geometry
    assert isinstance(geometry, ExtrudeIR)
    assert geometry.source is sketch.to_ir()


@pytest.mark.parametrize(
    ("distance", "direction"),
    [
        (0, None),
        (True, None),
        (float("nan"), None),
        ((20, -20), None),
        ((10, 20), None),
        ((-20, 20), Direction.BOTH),
        (-40, Direction.NEGATIVE),
    ],
)
def test_invalid_extent(distance, direction) -> None:
    with pytest.raises(ForgeError, match="Expected nonzero"):
        Circle2D(d=20).extrude(distance, dir=direction)
