"""Public authoring, explicit creation and native persisted dimensions."""

import json
from math import sqrt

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
        write_model_evidence(output, model, result, (body,), backend)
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


@pytest.mark.verifies(
    "VER-DRAWING-SC-TANGENT-EDGES", id="TEST-DRAWING-SC-TANGENT-EDGES"
)
def test_public_drawing_tangent_edges(native_case, forge_session, native_query):
    """Given: A 40x20 plate with R5 vertical rounds and three drawing intents.
    When: Create default, visible and explicitly overridden tangent-edge views.
    Then: Silhouettes remain, and the linked isometric view follows the front.
    """
    output, command = native_case("drawing_tangent_edges")
    source = """
from cbpf import Box, Component, DrawingView, Edges

with Component("RoundedPlate") as model:
    Box(40, 20, 10).fillet(5, edges=Edges.VERTICAL)

views = {
    "front": DrawingView(at=(65, 110)),
    "top": DrawingView(at=(65, 165)),
    "right": DrawingView(at=(140, 110)),
    "iso": DrawingView(at=(220, 150)),
}
model.with_drawing(name="Inherited", scale="1:1", views=views)
model.with_drawing(name="Shown", scale="1:1", views=views, tangent_edges=True)
model.with_drawing(
    name="Mixed", scale="1:1", tangent_edges=False,
    views={
        **views,
        "front": DrawingView(at=(65, 110), tangent_edges=True),
        "right": DrawingView(at=(140, 110), tangent_edges=False),
    },
)
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="drawing_tangent_edges.py")
        forge.execute(model)
        before = forge.measure()
        assert len(before) == 1 and before[0].closed
        for drawing in forge.create_drawings(model):
            inspected = forge.inspect_drawing(drawing)
            (sheet,) = inspected["sheets"]
            native_query(backend, "drawing.open", {"drawing": inspected["id"]})
            try:
                native_query(backend, "drawing.scene", {"sheet": sheet["id"]})
                for x, silhouette, visible in (
                    (50, 45, drawing.name != "Inherited"),
                    (135, 130, drawing.name == "Shown"),
                ):
                    outline = native_query(
                        backend,
                        "drawing.scene.line",
                        {
                            "sheet": sheet["id"],
                            "point_mm": [silhouette, 110],
                            "band_mm": 0.1,
                        },
                    )["line"]
                    assert outline is not None
                    tangent = native_query(
                        backend,
                        "drawing.scene.line",
                        {"sheet": sheet["id"], "point_mm": [x, 110], "band_mm": 0.1},
                    )["line"]
                    view = native_query(
                        backend, "drawing.view.inspect", {"view": outline["view"]}
                    )
                    assert view["settings"]["tangent_edges"]["value"] == (
                        "show" if visible else "hide"
                    )
                    if visible:
                        assert tangent is not None and tangent["source"]["tangent"]
                    else:
                        assert tangent is None

                (front,) = [view for view in sheet["views"] if view["kind"] == "base"]
                (iso,) = [
                    view for view in sheet["views"] if view["kind"] == "pictorial"
                ]
                assert iso["parent"] == front["id"]
                iso_view = native_query(
                    backend, "drawing.view.inspect", {"view": iso["id"]}
                )
                assert iso_view["linked"]
                settings = iso_view["settings"]["tangent_edges"]
                visible = drawing.name != "Inherited"
                assert settings["set"] is None
                assert settings["value"] == ("show" if visible else "hide")
                if drawing.name == "Mixed":
                    assert settings["from"] == "parent"
                    assert settings["parent"] == front["id"]

                # Project the midpoint (15, -10, 0) of the vertical
                # tangent edge into the standard front-right isometric view.
                tangent = native_query(
                    backend,
                    "drawing.scene.line",
                    {
                        "sheet": sheet["id"],
                        "point_mm": [220 + 5 / sqrt(2), 150 - 25 / sqrt(6)],
                        "band_mm": 0.1,
                    },
                )["line"]
                if visible:
                    assert tangent is not None
                    assert tangent["view"] == iso["id"]
                    assert tangent["source"]["tangent"]
                else:
                    assert tangent is None
            finally:
                native_query(backend, "drawing.close", {})
            forge.export(drawing, output / f"{drawing.name}.png")
        assert forge.measure() == before
