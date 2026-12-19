from pathlib import Path

import pytest

from cbpf import Circle2D, ForgeError, Plane, Rectangle2D, Sketch
from cbpf.forge import Forge
from cbpf.ir import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.ir.operations.profile import Move2DIR


def test_sketch_collects_each_entity_once() -> None:
    with Sketch("Plate", Plane.XZ) as sketch:
        Rectangle2D(60, 40)
        circle = Circle2D(d=8)
        assert circle.move(x=-20) is circle
        circle.move(y=3)
    intent = sketch.to_ir()
    moved = intent.entity_source(1)
    assert isinstance(moved, Move2DIR)
    assert isinstance(moved.source, Move2DIR)
    assert moved.source.source == Circle2DIR(8)
    assert moved.source.offset == (-20, 0)
    assert moved.offset == (0, 3)
    assert moved.operations[0] is moved.source
    assert moved.operations[1] is moved
    assert circle.to_ir() is moved
    assert intent.entity_geometries() == (
        Rectangle2DIR(60, 40),
        Circle2DIR(8, (-20, 3)),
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
    assert Circle2D(d=2).to_ir() == Circle2DIR(2)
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
    assert isinstance(Forge().load_file_model(path).objects[0], SketchIR)
