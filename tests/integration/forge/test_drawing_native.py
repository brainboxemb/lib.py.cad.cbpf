"""Public authoring, explicit creation and native persisted dimensions."""

import json

import pytest

from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies(
    "VER-DRAWING-SC-SAVED-DIMENSION", id="TEST-DRAWING-SC-SAVED-DIMENSION"
)
def test_public_drawing_saved_dimension(native_case, forge_session, native_query):
    """Given: A public drawing with a face dimension on an editable plate.
    When: Create it explicitly, save and reopen, then change the width.
    Then: The same native dimension follows the geometry without Python rerun.
    """
    source = """
from cbpf import Box, Component, DrawingDimension, Parameter
width = Parameter("width_mm", 60)
with Component("Target") as target:
    Box(width, 40, 10)
with Component("Other") as other:
    Box(20, 20, 20)
other.at(x=85)
model = (target + other).with_drawing(
    target, name="Plate",
    dimensions=(DrawingDimension.faces(
        "front", (-30, 0, 0), (30, 0, 0), direction="horizontal",
    ),),
)
"""
    output, command = native_case("drawing_saved_dimension")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="drawing.py")
        result = forge.execute(model)
        drawing = forge.create_drawing(model, name="Plate")
        assert forge.create_drawings(model)[0] is drawing
        inspected = forge.inspect_drawing(drawing)
        (output / "Plate.json").write_text(json.dumps(inspected, indent=2))
        dimension_ids = [
            json.loads(row["response"]["result"]["content"][0]["text"])["dimension"]
            for row in backend.trace
            if row.get("response", {}).get("result", {}).get("content")
            and row["response"]["result"]["content"][0].get("type") == "text"
            and '"dimension"' in row["response"]["result"]["content"][0].get("text", "")
            and isinstance(
                json.loads(row["response"]["result"]["content"][0]["text"]).get(
                    "dimension"
                ),
                str,
            )
        ]
        assert dimension_ids
        dimension_id = dimension_ids[0]
        forge.export(drawing, output / "Plate.pdf")
        forge.export(drawing, output / "Plate.png")
        forge.save(output / "model.sc")
        forge.export(result, output / "model.step")
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        with pytest.raises(ForgeError, match="current executed model"):
            forge.export(drawing, output / "stale.pdf")
        for width in (60, 80, 60):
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
