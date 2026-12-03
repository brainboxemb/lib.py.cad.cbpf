"""Catalog Vent Plate dimensions and native direct through-all feature pattern."""

import json
import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_SOURCE = """
from forge import Anchor, Box, Edges, Faces, Rectangle2D, Sketch

length_mm = 120
width_mm = 80
thickness_mm = 4
fillet_mm = 8
vent_length_mm = 6
vent_width_mm = 14
offset_x_mm = 21
offset_y_mm = 19
columns_count = 6
rows_count = 3
pitch_x_mm = 16
pitch_y_mm = 22

plate = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM + Anchor.LEFT + Anchor.FRONT)
plate = plate.fillet(fillet_mm, edges=Edges.VERTICAL)
with Sketch("Vent", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(vent_length_mm, vent_width_mm).move(x=offset_x_mm, y=offset_y_mm)

vent_cut = sketch.extrude(through_all=True)
plate = plate - vent_cut
plate = plate.rectangular_pattern(
    vent_cut,
    count=(columns_count, rows_count),
    spacing=(pitch_x_mm, pitch_y_mm),
)
"""


def test_direct_vent_pattern_native():
    output, command = _runtime("direct_vent_pattern")
    forge = Forge()
    model = forge.load_model(_SOURCE, filename="direct_vent_pattern.py")
    assert len(model.objects) == 1
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            commands = [c.to_dict() for c in backend.last_commands]
            assert sum(c["command"] == "sketch.create" for c in commands) == 1
            assert sum(c["command"] == "sketch.rectangle.center" for c in commands) == 1
            assert sum(c["command"] == "solid.fillet" for c in commands) == 1
            (cut,) = [c for c in commands if c["command"] == "solid.extrude"]
            assert cut["params"]["operation"] == "cut"
            assert cut["params"]["through_all"] is True
            (pattern,) = [
                c for c in commands if c["command"] == "solid.pattern.rectangular"
            ]
            assert len(pattern["params"]["features"]) == 1
            assert "bodies" not in pattern["params"]
            (sketch_id,) = result.created_sketches
            frame = _query(backend, "sketch.inspect", {"sketch": sketch_id})["plane"]
            assert frame["origin"] == pytest.approx((0, 0, 4)), frame
            assert frame["x_dir"] == pytest.approx((1, 0, 0)), frame
            assert frame["y_dir"] == pytest.approx((0, 1, 0)), frame
            _verify(forge, backend, 4, 6, 3, 16)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "initial", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            _verify(fresh, reopened, 4, 6, 3, 16)
            for name, value, expected in (
                ("columns_count", 5, (4, 5, 3, 16)),
                ("pitch_x_mm", 18, (4, 5, 3, 18)),
                ("rows_count", 2, (4, 5, 2, 18)),
                ("thickness_mm", 6, (6, 5, 2, 18)),
                ("vent_length_mm", 8, (6, 5, 2, 18, 8, 14)),
                ("vent_width_mm", 12, (6, 5, 2, 18, 8, 12)),
                ("offset_x_mm", 23, (6, 5, 2, 18, 8, 12, 23)),
                ("offset_y_mm", 21, (6, 5, 2, 18, 8, 12, 23, 21)),
            ):
                change = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
                _verify(fresh, reopened, *expected)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen", reopened.trace)


def _verify(
    forge,
    backend,
    height,
    columns,
    rows,
    pitch,
    vent_length=6,
    vent_width=14,
    offset_x=21,
    offset_y=19,
):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((0, 0, 0))
    assert body.maximum == pytest.approx((120, 80, height))
    area = 120 * 80 - (4 - math.pi) * 8**2 - columns * rows * vent_length * vent_width
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    xs = []
    ys = []
    for face in faces:
        normal = face.get("plane_normal")
        if normal is None:
            continue
        x, y, _ = face["point"]
        if abs(normal[0]) == pytest.approx(1) and 1 < x < 119:
            xs.append(round(x, 6))
        if abs(normal[1]) == pytest.approx(1) and 1 < y < 79:
            ys.append(round(y, 6))
    expected_x = {
        offset_x + index * pitch + offset
        for index in range(columns)
        for offset in (-vent_length / 2, vent_length / 2)
    }
    expected_y = {
        offset_y + index * 22 + offset
        for index in range(rows)
        for offset in (-vent_width / 2, vent_width / 2)
    }
    assert body.volume_mm3 == pytest.approx(area * height, abs=1e-4), (xs, ys)
    assert set(xs) == expected_x and len(xs) == 2 * columns * rows
    assert set(ys) == expected_y and len(ys) == 2 * columns * rows


def _write(output: Path, label: str, trace):
    (output / (label + "-session.json")).write_text(json.dumps(trace, indent=2))
