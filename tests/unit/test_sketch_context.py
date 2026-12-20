from pathlib import Path

import pytest

from cbpf import Circle2D, ForgeError, Path2D, Plane, Rectangle2D, Sketch
from cbpf.forge import Forge
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.construction.sketch import active_sketch
from cbpf.ir import Circle2DIR, PathIR, Rectangle2DIR, SketchIR
from cbpf.ir.operations.profile import Move2DIR


def test_sketch_collects_each_entity_once() -> None:
    with Sketch("Plate", Plane.XZ) as sketch:
        Rectangle2D(60, 40)
        circle = Circle2D(d=8)
        assert circle.move(x=-20) is circle
        circle.move(y=3)
        assert "_entity" not in vars(circle)
    assert sketch._builder is None
    assert "_entity" not in vars(circle)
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
    assert broken._builder is None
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


def test_failed_sketch_registration_restores_owner_and_scope(monkeypatch) -> None:
    """A failed root write must not leave a completed sketch or active builder."""
    import cbpf.frontend.sketches.sketch as sketch_module

    original = sketch_module.register

    def fail_after_register(*args, **kwargs):
        original(*args, **kwargs)
        raise ForgeError("INVALID_SKETCH", "Injected failure.", "model_definition")

    with collect_roots() as roots:
        existing = Circle2D(d=4)
        failed = Sketch("Failed")
        with monkeypatch.context() as patch:
            patch.setattr(sketch_module, "register", fail_after_register)
            with pytest.raises(ForgeError, match="Injected failure"):
                with failed:
                    entity = Rectangle2D(10, 5)
        assert tuple(roots.values()) == (existing,)
        assert active_sketch() is None
        assert failed._builder is None
        with pytest.raises(ForgeError, match="Complete"):
            failed.to_ir()
        with pytest.raises(ForgeError, match="Complete"):
            entity.to_ir()
        with Sketch("Recovered") as recovered:
            Rectangle2D(10, 5)
        assert tuple(roots.values()) == (existing, recovered)


def test_unfinished_chain_releases_builder() -> None:
    with collect_roots() as roots:
        with pytest.raises(ForgeError, match="Finish the open chain"):
            with Sketch() as unfinished:
                unfinished.chain(start=(0, 0)).line_to((10, 0))
        assert not roots
        assert unfinished._builder is None
        assert active_sketch() is None
        with pytest.raises(ForgeError, match="Complete"):
            unfinished.to_ir()


def test_finished_open_path_uses_one_owner_index() -> None:
    """Given: A finished incremental open path inside a sketch.
    When: Inspect its owner, operations and serialized geometry.
    Then: Keep one sketch entity and refuse unsupported edits or reuse.
    """
    with collect_roots() as roots:
        with Sketch("Guide") as sketch:
            builder = sketch.chain(start=(0, 0)).line_to((10, 0))
            path = builder.finish()
            assert type(path) is Path2D
            assert path._owner is sketch
            assert path._index == 0
            assert "_entity" not in vars(path)
            assert not roots
            with pytest.raises(ForgeError):
                path.move(x=1)
            with pytest.raises(ForgeError):
                path.copy()
            with pytest.raises(ForgeError):
                builder.finish()
        assert tuple(roots.values()) == (sketch,)
        ir = sketch.to_ir()
        assert isinstance(path.to_ir(), PathIR)
        assert ir.entities == (path.to_ir(),)
        assert ir.open_path is path.to_ir()
        assert ir.to_dict()["entities"] == [path.to_ir().to_dict()]
        assert "open_chain" not in ir.to_dict()
