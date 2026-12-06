"""Native final-design drawing parity from neutral model intent."""

import json
from dataclasses import replace

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, ShapeIR
from cbpf.ir.drawing import (
    DrawingDimension,
    DrawingIR,
    DrawingNote,
    DrawingRevision,
    DrawingView,
)
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-DRAWING-SC-EXPORT", id="TEST-DRAWING-SC-EXPORT")
def test_native_drawing_and_export(native_case, native_session, native_query):
    """Given: Two components, one drawing target and two sheet declarations.
    When: Execute only geometry; create, inspect, export and save explicitly.
    Then: Four views isolate the target; width is real; both sheets persist.
    """
    output, command = native_case("drawing_native")
    plate = ComponentIR("Plate", (ShapeIR(BoxIR(80, 50, 8), name="PlateBody"),))
    other = ComponentIR("Other", (ShapeIR(BoxIR(20, 20, 20), name="OtherBody"),))
    first = DrawingIR(plate, "SamplePlate")
    second = DrawingIR(
        plate,
        "Technical",
        scale="1:1",
        views=(("iso", DrawingView(at=(220, 130), visual_style="shaded")),),
        properties=(("author", "CBPF"),),
        title_block=(("title", "Technical plate"),),
        title_block_style="compact",
        revision=DrawingRevision(revision="A", hidden=True),
        notes=(DrawingNote("All dimensions in mm", (20, 25)),),
        dimensions=(
            DrawingDimension.faces(
                "front",
                (-40, 0, 0),
                (40, 0, 0),
                direction="horizontal",
            ),
        ),
    )
    model = ModelIR((plate, other), drawings=(first, second))
    with native_session(output, command) as backend:
        result = backend.execute(model)
        before = backend.measure()
        assert len(before) == 2
        assert sorted(body.volume_mm3 for body in before) == pytest.approx(
            [8000, 32000]
        )
        assert not any(
            row.get("request", {})
            .get("params", {})
            .get("arguments", {})
            .get("command", "")
            .startswith("drawing.")
            for row in backend.trace
        )
        with pytest.raises(ForgeError, match="current executed model"):
            backend.create_drawings(ModelIR((plate, other), drawings=(first, second)))
        with pytest.raises(ForgeError) as invalid:
            backend.create_drawings(model, name="unknown")
        assert invalid.value.code == "INVALID_DRAWING"
        (technical,) = backend.create_drawings(model, name="Technical")
        sample, same = backend.create_drawings(model)
        assert same is technical
        assert backend.measure() == before
        inspected = backend.inspect_drawing(technical)
        assert len(inspected["sheets"][0]["views"]) == 4
        assert inspected["sheets"][0]["orientation"] == "landscape"
        (output / "Technical.json").write_text(json.dumps(inspected, indent=2))
        backend.export(result, output / "model.step")
        backend.export(result, output / "model.stl")
        backend.export(result, output / "model.png")
        for drawing in (sample, technical):
            backend.export(drawing, output / f"{drawing.name}.pdf")
            backend.export(drawing, output / f"{drawing.name}.png")
        assert (output / "model.step").read_bytes().startswith(b"ISO-10303-21")
        assert (output / "model.stl").stat().st_size > 84
        assert (output / "Technical.pdf").read_bytes().startswith(b"%PDF-")
        assert (
            (output / "Technical.png")
            .read_bytes()
            .startswith(bytes.fromhex("89504e470d0a1a0a"))
        )
        assert backend.measure() == before
        with pytest.raises(ForgeError, match="current executed model"):
            backend.export(replace(result), output / "foreign.step")
        with pytest.raises(ForgeError) as invalid:
            backend.export(technical, output / "wrong.step")
        assert invalid.value.code == "INVALID_EXPORT_FORMAT"
        assert not (output / "foreign.step").exists()
        assert not (output / "wrong.step").exists()
        before_files = set(output.iterdir())
        for source, kind in (
            (result, "step"),
            (result, "stl"),
            (result, "png"),
            (technical, "pdf"),
            (technical, "png"),
            (result, "sc"),
        ):
            data = backend.export(source, format=kind)
            assert isinstance(data, bytes) and data
            if kind == "step":
                assert data.startswith(b"ISO-10303-21")
            elif kind == "png":
                assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
            elif kind == "pdf":
                assert data.startswith(b"%PDF-")
            elif kind == "sc":
                (output / "memory.sc").write_bytes(data)
        assert set(output.iterdir()) == before_files | {output / "memory.sc"}
        with pytest.raises(ForgeError) as invalid:
            backend.export(result, output / "bad.step", format="png")
        assert invalid.value.code == "INVALID_EXPORT_FORMAT"
        backend.export(result, output / "model.sc")
        native_query(backend, "file.new", {})
        with pytest.raises(ForgeError, match="current executed model"):
            backend.export(technical, output / "stale.pdf")
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "memory.sc")})
        reopened = native_query(backend, "drawing.open", {"drawing": inspected["id"]})
        assert reopened["id"] == inspected["id"]
        assert len(reopened["sheets"][0]["views"]) == 4
        native_query(backend, "drawing.close", {})
