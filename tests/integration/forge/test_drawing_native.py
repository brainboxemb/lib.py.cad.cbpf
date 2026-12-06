"""Public authoring, explicit creation and native persisted dimensions."""

import json

import pytest

from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies(
    "VER-DRAWING-SC-SAVED-DIMENSION", id="TEST-DRAWING-SC-SAVED-DIMENSION"
)
def test_public_drawing_saved_dimension(
    native_case, forge_session, native_query, snapshot_examples, write_model_evidence
):
    """Given: A public drawing with a face dimension on an editable plate.
    When: Create it explicitly, save and reopen, then change the width.
    Then: The same native dimension follows the geometry without Python rerun.
    """
    output, command = native_case("technical_drawing")
    folder = snapshot_examples / "technical_drawing"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed and body.volume_mm3 == pytest.approx(80 * 50 * 8)
        drawing = forge.create_drawing(model, name="SamplePlate")
        assert forge.create_drawings(model)[0] is drawing
        inspected = forge.inspect_drawing(drawing)
        (sheet,) = inspected["sheets"]
        (dimension_id,) = [
            dimension for view in sheet["views"] for dimension in view["dimensions"]
        ]
        assert len(sheet["notes"]) == 1
        (output / "SamplePlate.json").write_text(json.dumps(inspected, indent=2))
        forge.set_export_dir(output)
        assert forge.export(drawing, "SamplePlate.pdf") == output / "SamplePlate.pdf"
        forge.export(drawing, "SamplePlate.png")
        forge.export(result, "model.sc")
        forge.export(result, "model.step")
        assert (
            forge.export(result, "renders/front.png", view="front")
            == output / "renders/front.png"
        )
        write_model_evidence(output, model, result, body, backend)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        with pytest.raises(ForgeError, match="current executed model"):
            forge.export(drawing, output / "stale.pdf")
        for width in (80, 60, 80):
            changed = native_query(
                backend, "parameters.change", {"name": "width_mm", "expression": width}
            )
            assert changed["errors"] == []
            native_query(backend, "drawing.open", {"drawing": inspected["id"]})
            measured = native_query(
                backend, "drawing.dimension.inspect", {"dimension": dimension_id}
            )
            assert measured["status"] == "ok"
            assert measured["value"] == pytest.approx(width)
            native_query(backend, "drawing.close", {})
