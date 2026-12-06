"""Explicit drawing and export operations through the backend contract."""

from pathlib import Path

from cbpf.backend import DrawingResult, ExecutionResult
from cbpf.backend.core.contracts import Backend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


class RecordingBackend(Backend):
    def __init__(self):
        self.calls = []
        self.result = ExecutionResult("execution", "recording", ())
        self.drawing = DrawingResult("execution", "Plate", "Plate")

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

    def export(self, source, path):
        self.calls.append(("export", source, path))

    def measure(self):
        return ()

    def save(self, path):
        self.calls.append(("save", path))

    def screenshot(self, **kwargs):
        return b""


def test_explicit_drawing_actions():
    forge = Forge()
    backend = RecordingBackend()
    forge.configure_backend(backend)
    model = ModelIR(())
    with forge:
        result = forge.execute(model)
        assert backend.calls == ["open", ("execute", model)]
        drawing = forge.create_drawing(model, name="Plate")
        assert drawing is backend.drawing
        assert forge.create_drawings(model) == (drawing,)
        assert forge.inspect_drawing(drawing) == {"name": "Plate"}
        forge.export(result, "plate.step")
        forge.export(drawing, "plate.pdf")
        forge.save("plate.sc")
    assert backend.calls == [
        "open",
        ("execute", model),
        ("create", model, "Plate"),
        ("create", model, None),
        ("inspect", drawing),
        ("export", result, Path("plate.step")),
        ("export", drawing, Path("plate.pdf")),
        ("save", Path("plate.sc")),
        "close",
    ]
