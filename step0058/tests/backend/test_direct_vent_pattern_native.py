"""Independent Vent Plate-style regression with a direct through-all source."""

import json
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_SOURCE = """
from forge import Anchor, Box, Faces, Rectangle2D, Sketch

thickness_mm = 5
count_count = 3
pitch_mm = 40

plate = Box(180, 70, thickness_mm, anchor=Anchor.BOTTOM)
with Sketch("Vent", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(20, 5).move(x=-50, y=-20)

vent = sketch.extrude(through_all=True)
plate = plate - vent
plate = plate.rectangular_pattern(vent, count=(count_count, 2), spacing=(pitch_mm, 20))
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
            forge.execute(model)
            commands = [c.to_dict() for c in backend.last_commands]
            (cut,) = [c for c in commands if c["command"] == "solid.extrude"]
            assert cut["params"]["operation"] == "cut"
            assert cut["params"]["through_all"] is True
            (pattern,) = [
                c for c in commands if c["command"] == "solid.pattern.rectangular"
            ]
            assert len(pattern["params"]["features"]) == 1
            assert "bodies" not in pattern["params"]
            _verify(forge, backend, 5, 3, 40)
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
            _verify(fresh, reopened, 5, 3, 40)
            for name, value, expected in (
                ("count_count", 4, (5, 4, 40)),
                ("pitch_mm", 35, (5, 4, 35)),
                ("thickness_mm", 8, (8, 4, 35)),
            ):
                change = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
                _verify(fresh, reopened, *expected)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen", reopened.trace)


def _verify(forge, backend, height, count, pitch):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-90, -35, 0))
    assert body.maximum == pytest.approx((90, 35, height))
    assert body.volume_mm3 == pytest.approx((180 * 70 - count * 2 * 20 * 5) * height)
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    xs = []
    ys = []
    for face in faces:
        normal = face.get("plane_normal")
        if normal is None:
            continue
        x, y, _ = face["point"]
        if abs(normal[0]) == pytest.approx(1) and abs(x) < 89:
            xs.append(round(x, 6))
        if abs(normal[1]) == pytest.approx(1) and abs(y) < 34:
            ys.append(round(y, 6))
    expected_x = {
        -50 + index * pitch + offset
        for index in range(count)
        for offset in (-10, 10)
    }
    assert set(xs) == expected_x and len(xs) == count * 4
    assert set(ys) == {-22.5, -17.5, -2.5, 2.5} and len(ys) == count * 4


def _write(output: Path, label: str, trace):
    (output / (label + "-session.json")).write_text(json.dumps(trace, indent=2))
