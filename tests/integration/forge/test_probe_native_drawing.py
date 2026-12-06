"""Exploratory native drawing observations, not an accepted Forge API."""

import pytest


def test_observe_native_drawing(native_case, forge_session, native_query):
    """Observe production-style native drawing of one of two occurrences."""
    source = """
from forge import Box, Component, Parameter
width = Parameter("width_mm", 60)
with Component("Target") as target:
    Box(width, 40, 10)
with Component("Other") as other:
    Box(20, 20, 20)
other.at(x=85)
model = target + other
"""
    output, command = native_case("probe_drawing")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="drawing_probe.py"))
        target = next(c for c in result.created_components if c.name == "Target")
        occurrence = target.occurrence
        assert type(occurrence) is int and occurrence > 0
        created = native_query(
            backend,
            "drawing.create",
            {"name": "Target drawing", "template": "iso-a4-part", "first_sheet_name": "Part"},
        )
        drawing = created["id"]
        (sheet,) = created["sheets"]
        (current_source,) = [s for s in created["sources"] if s.get("path") is None]
        sheet_id = sheet["id"]
        native_query(
            backend,
            "drawing.sheet.set",
            {
                "sheet": sheet_id,
                "orientation": "landscape",
                "documents": {"source": current_source["id"], "component": target.component},
                "title_block": "compact",
                "title_block_overrides": {"title": "Target plate"},
            },
        )
        native_query(backend, "drawing.properties.set", {"values": {"author": "Forge"}})
        native_query(backend, "drawing.revision.add", {"set": {"revision": "A", "description": "Probe", "hidden": True}})
        standard = native_query(
            backend, "drawing.view.standard", {"sheet": sheet_id, "iso": True, "gap_mm": 20}
        )
        views = [standard[k] for k in ("view", "top", "right", "iso")]
        assert len(set(views)) == 4
        for view in (standard["view"], standard["iso"]):
            native_query(
                backend,
                "drawing.view.edit",
                {"view": view, "set": {"source": {"occurrences": [[occurrence]]}}},
            )
        native_query(backend, "drawing.view.edit", {"view": standard["iso"], "set": {"visual_style": "shaded"}})
        for view in views:
            inspected = native_query(backend, "drawing.view.inspect", {"view": view})
            drawn = [b for b in inspected["bodies"] if b["drawn"]]
            assert drawn and all(b["path"] == [occurrence] for b in drawn)
        observed = native_query(
            backend,
            "drawing.dimension.add",
            {
                "view": standard["view"],
                "kind": {"faces": {
                    "a": {"point": [-30, 0, 0], "path": [occurrence]},
                    "b": {"point": [30, 0, 0], "path": [occurrence]},
                    "direction": "horizontal",
                }},
                "offset_mm": 10,
                "decimals": 2,
            },
        )
        dimension = observed["dimension"]
        _verify_dimension(backend, native_query, dimension)
        note = native_query(
            backend, "drawing.note.add",
            {"anchor": {"sheet": sheet_id}, "at": [20, 20], "content": "Probe note", "cap_mm": 3.5},
        )
        assert note["note"]
        native_query(backend, "drawing.inspect", {})
        native_query(backend, "drawing.check", {"sheet": sheet_id})
        native_query(
            backend, "drawing.export",
            {"sheet": sheet_id, "format": "pdf", "path": str(output / "drawing.pdf")},
        )
        native_query(
            backend, "drawing.export",
            {"sheet": sheet_id, "format": "png", "path": str(output / "drawing.png"), "dpi": 100},
        )
        assert (output / "drawing.pdf").read_bytes().startswith(b"%PDF-")
        assert (output / "drawing.png").read_bytes().startswith(bytes.fromhex("89504e470d0a1a0a"))
        native_query(backend, "drawing.close", {})
        forge.save(output / "model.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        reopened = native_query(backend, "drawing.open", {"drawing": drawing})
        assert reopened["id"] == drawing
        assert len(reopened["sheets"][0]["views"]) == 4
        _verify_dimension(backend, native_query, dimension)
        native_query(backend, "drawing.close", {})
        for width in (80, 60):
            edited = native_query(backend, "parameters.change", {"name": "width_mm", "expression": width})
            assert edited["errors"] == []
            native_query(backend, "drawing.open", {"drawing": drawing})
            _verify_dimension(backend, native_query, dimension, width)
            native_query(backend, "drawing.close", {})


def _verify_dimension(backend, query, dimension, width=60):
    measured = query(backend, "drawing.dimension.inspect", {"dimension": dimension})
    assert measured["status"] == "ok"
    assert measured["value"] == pytest.approx(width)
