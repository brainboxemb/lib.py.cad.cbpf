"""Native final-design drawing parity from neutral model intent."""

import json
import math
from dataclasses import replace

import pytest

from cbpf.ir import BooleanIR, BoxIR, ComponentIR, CylinderIR, ModelIR, Shape3DIR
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
    Then: Views isolate the target; three dimension kinds measure real geometry;
          metadata, export options and persisted sheets match the declaration.
    """
    output, command = native_case("drawing_native")
    blank = Shape3DIR(BoxIR(80, 50, 8), name="PlateBody")
    bore = Shape3DIR(CylinderIR(10, 12))
    plate = ComponentIR("Plate", (Shape3DIR(BooleanIR(blank, bore, "cut")),))
    other = ComponentIR("Other", (Shape3DIR(BoxIR(20, 20, 20), name="OtherBody"),))
    first = DrawingIR(plate, "SamplePlate")
    second = DrawingIR(
        plate,
        "Technical",
        scale="1:1",
        views=(
            ("front", DrawingView(at=(65, 110))),
            ("top", DrawingView(at=(65, 165))),
            ("right", DrawingView(at=(140, 110))),
            ("iso", DrawingView(at=(220, 150), visual_style="shaded")),
        ),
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
            DrawingDimension.linear(
                "top",
                (-40, -25, 4),
                (40, -25, 4),
                direction="horizontal",
            ),
            DrawingDimension.radial(
                "top",
                (3, 4, 4),
                diameter=True,
                override_text="DIA {value}",
                line_through_mm=(115, 165),
            ),
        ),
    )
    model = ModelIR((plate, other), drawings=(first, second))
    with native_session(output, command) as backend:
        result = backend.execute(model)
        before = backend.measure()
        assert len(before) == 2
        assert sorted(body.volume_mm3 for body in before) == pytest.approx(
            [8000, 32000 - math.pi * 25 * 8]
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
        assert inspected["properties"]["author"] == "CBPF"
        sheet = inspected["sheets"][0]
        assert sheet["title_block_overrides"]["title"] == "Technical plate"
        assert inspected["revisions"]["rows"][-1]["revision"] == "A"
        assert inspected["revisions"]["rows"][-1]["hidden"] is True
        native_query(backend, "drawing.open", {"drawing": inspected["id"]})
        try:
            _assert_linked_sources(backend, native_query, sheet)
            dimensions = [
                native_query(
                    backend, "drawing.dimension.inspect", {"dimension": identity}
                )
                for view in sheet["views"]
                for identity in view["dimensions"]
            ]
            assert len(dimensions) == 3
            assert sorted(d["value"] for d in dimensions) == pytest.approx([10, 80, 80])
            assert all(d["status"] in ("ok", "overridden") for d in dimensions)
            (note_id,) = sheet["notes"]
            note = native_query(backend, "drawing.note.inspect", {"note": note_id})
            assert note["text"] == "All dimensions in mm"
            assert note["status"] == "ok"
        finally:
            native_query(backend, "drawing.close", {})
        (output / "dimensions.json").write_text(json.dumps(dimensions, indent=2))
        (output / "Technical.json").write_text(json.dumps(inspected, indent=2))
        backend.export(result, output / "model.step")
        backend.export(result, output / "model.stl", quality="fine")
        for options in (
            {"quality": "bad"},
            {"chord_mm": 0},
            {"quality": "fine", "chord_mm": 0.1},
        ):
            with pytest.raises(ForgeError) as invalid:
                backend.export(result, output / "bad.stl", **options)
            assert invalid.value.code == "INVALID_EXPORT_OPTIONS"
        assert not (output / "bad.stl").exists()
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
            options = {"chord_mm": 0.1} if kind == "stl" else {}
            data = backend.export(source, format=kind, **options)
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
        _assert_linked_sources(backend, native_query, reopened["sheets"][0])
        native_query(backend, "drawing.close", {})


def _assert_linked_sources(backend, query, sheet):
    views = [
        query(backend, "drawing.view.inspect", {"view": view["id"]})
        for view in sheet["views"]
    ]
    (front,) = [view for view in views if view["kind"] == "base"]
    source = front["settings"]["occurrences"]
    assert source["from"] == "this"
    assert source["set"] == source["value"]
    assert len(source["value"]) == 1
    for view in views:
        drawn = [body for body in view["bodies"] if body["drawn"]]
        (plate,) = drawn
        assert plate["body"] == "PlateBody"
        assert source["value"] == [plate["path"]]
        if view is not front:
            inherited = view["settings"]["occurrences"]
            assert inherited["from"] == "parent"
            assert inherited["parent"] == front["view"]
            assert inherited["set"] is None
            assert inherited["value"] == source["value"]
    (iso,) = [view for view in views if view["kind"] == "pictorial"]
    assert iso["settings"]["visual_style"]["value"] == "shaded"


@pytest.mark.verifies("VER-DRAWING-SC-EXPORT", id="TEST-DRAWING-SC-ISO7200")
def test_iso7200_title_block(native_case, native_session, native_query):
    """Given: A plate with six named ISO 7200 title block cells.
    When: Create and export the drawing, then save and reopen the model.
    Then: All six cells persist and the plate geometry is unchanged.
    """
    output, command = native_case("drawing_iso7200")
    plate = ComponentIR("Plate", (Shape3DIR(BoxIR(40, 20, 10)),))
    cells = {
        "title": "Sample plate",
        "identification_number": "part-01",
        "document_status": "Reference",
        "general_tolerances": "Not specified (reference only)",
        "material": "Unspecified",
        "mass": "Not specified",
    }
    intent = DrawingIR(
        plate, "ISO7200", title_block_style="iso-7200", title_block=tuple(cells.items())
    )
    model = ModelIR((plate,), drawings=(intent,))
    design = output / "model.sc"

    def check_cells(drawing):
        (sheet,) = drawing["sheets"]
        assert {key: sheet["title_block_overrides"][key] for key in cells} == cells

    with native_session(output, command) as backend:
        result = backend.execute(model)
        before = backend.measure()
        (body,) = before
        assert body.closed and body.volume_mm3 == pytest.approx(8000)
        (drawing,) = backend.create_drawings(model)
        inspected = backend.inspect_drawing(drawing)
        check_cells(inspected)
        for extension, signature in (
            ("pdf", b"%PDF-"),
            ("png", bytes.fromhex("89504e470d0a1a0a")),
        ):
            path = output / f"ISO7200.{extension}"
            backend.export(drawing, path)
            assert path.read_bytes().startswith(signature)
        assert backend.measure() == before
        backend.export(result, design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        reopened = native_query(backend, "drawing.open", {"drawing": inspected["id"]})
        check_cells(reopened)
        native_query(backend, "drawing.close", {})
        (body,) = backend.measure()
        assert body.closed and body.volume_mm3 == pytest.approx(8000)
