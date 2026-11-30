from pathlib import Path

import pytest

from forge import Circle2D, ForgeError, Plane, Rectangle2D, Sketch
from forge.forge import Forge
from forge.ir import Circle2DIR, Rectangle2DIR, SketchIR


def test_sketch_collects_each_entity_once() -> None:
    with Sketch("Plate", Plane.XZ) as sketch:
        Rectangle2D(60, 40)
        circle = Circle2D(d=8)
        assert circle.move(x=-20) is circle
        circle.move(y=3)
    assert sketch.to_ir() == SketchIR(
        "Plate", Plane.XZ, (Rectangle2DIR(60, 40), Circle2DIR(8, (-20, 3)))
    )
    with pytest.raises(ForgeError, match="active owner"):
        circle.move(x=1)
    with pytest.raises(ForgeError, match="reused"):
        with sketch:
            pass


def test_context_restored_on_error() -> None:
    with pytest.raises(RuntimeError):
        with Sketch() as broken:
            Circle2D(d=2)
            raise RuntimeError("abort")
    with pytest.raises(ForgeError, match="Complete"):
        broken.to_ir()
    with pytest.raises(ForgeError, match="inside"):
        Circle2D(d=2)
    with Sketch() as clean:
        with pytest.raises(ForgeError, match="Nested"):
            with Sketch():
                pass
        Rectangle2D(1, 2)
    assert len(clean.to_ir().entities) == 1


def test_invalid_entity_does_not_register() -> None:
    with Sketch() as sketch:
        with pytest.raises(ForgeError):
            Circle2D(d=0)
        circle = Circle2D(d=4)
        with pytest.raises(ForgeError):
            circle.move(x=float("nan"))
    assert sketch.to_ir().entities == (Circle2DIR(4),)


def test_loader_accepts_sketch() -> None:
    path = Path(__file__).resolve().parents[2] / "examples/sketch_plate/model.py"
    assert isinstance(Forge().load_model(path).objects[0], SketchIR)
