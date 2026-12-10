"""Explicit drawing and export operations through the backend contract."""

from pathlib import Path

from cbpf.backend import Design, Drawing, DrawingResult, ExecutionResult
from cbpf.backend.core.contracts import Backend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


class RecordingBackend(Backend):
    def __init__(self):
        self.calls = []
        self.result = Design("execution", "recording", ())
        self.drawing = Drawing("execution", "Plate", "Plate")

    def open(self):
        self.calls.append("open")

    def close(self):
        self.calls.append("close")

    def execute(self, model):
        self.calls.append(("execute", model))
        return self.result

    def create_drawings(self, model, *, name=None):
        self.calls.append(("create", model, name))
        return (self.drawing,)

    def inspect_drawing(self, drawing):
        self.calls.append(("inspect", drawing))
        return {"name": drawing.name}

    def export(self, source, path=None, **options):
        self.calls.append(("export", source, path, options))
        return b"artifact" if path is None else None

    def measure(self):
        return ()

    def save(self, path):
        self.calls.append(("save", path))

    def screenshot(self, **kwargs):
        return b""


def test_explicit_drawing_actions(tmp_path, monkeypatch):
    """Coordinate explicit drawing and export operations through the backend.

    Given: A recording backend and a selected export directory.
    When: Execute, create and export realized handles explicitly.
    Then: Resolve paths and return bytes without implicit operations.
    """
    monkeypatch.chdir(tmp_path)
    forge = Forge()
    backend = RecordingBackend()
    forge.configure_backend(backend)
    model = ModelIR(())
    with forge:
        design = forge.execute(model)
        assert backend.calls == ["open", ("execute", model)]
        assert isinstance(design, Design)
        assert ExecutionResult is Design
        assert DrawingResult is Drawing
        drawing = forge.create_drawing(model, name="Plate")
        assert drawing is backend.drawing
        assert forge.create_drawings(model) == (drawing,)
        assert forge.inspect_drawing(drawing) == {"name": "Plate"}
        assert forge.export(design, "plate.step") == tmp_path / "plate.step"
        forge.set_export_dir("output")
        assert forge.export(design, "plate.sc") == tmp_path / "output/plate.sc"
        absolute = tmp_path / "absolute.pdf"
        assert forge.export(drawing, absolute) == absolute
        assert forge.export(drawing, format="pdf") == b"artifact"
        assert (
            forge.export(design, format="png", view="front", width=1024) == b"artifact"
        )
        assert forge.export(design, format="stl", chord_mm=0.1) == b"artifact"
        forge.save("legacy.sc")
    assert [
        row[2] for row in backend.calls if isinstance(row, tuple) and row[0] == "export"
    ] == [
        tmp_path / "plate.step",
        tmp_path / "output/plate.sc",
        absolute,
        None,
        None,
        None,
    ]
    assert backend.calls[-4][3]["view"] == "front"
    assert backend.calls[-4][3]["width"] == 1024
    assert backend.calls[-3][3]["chord_mm"] == 0.1
    assert backend.calls[-2:] == [("save", Path("legacy.sc")), "close"]
