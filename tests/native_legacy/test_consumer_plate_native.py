"""Independent Plate regression: native fillet, hole and feature pattern."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


@pytest.mark.verifies("VER-SOLPAT-NATIVE-PLATE", id="TEST-SOLPAT-NATIVE-PLATE")
def test_consumer_plate_native():
    output, command = _runtime("consumer_plate")
    folder = Path(__file__).resolve().parents[2] / "examples/consumer_plate"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    design = output / "model.sc"
    with forge:
        try:
            result = forge.execute(model)
            evidence["initial"] = _verify(forge, backend, 10, 70, 30)
            commands = [c.to_dict() for c in backend.last_commands]
            holes = [c for c in commands if c["command"] == "solid.hole"]
            assert len(holes) == 1
            assert "depth" not in holes[0]["params"]
            assert sum(c["command"] == "solid.fillet" for c in commands) == 1
            assert (
                sum(c["command"] == "solid.pattern.rectangular" for c in commands) == 1
            )
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design)})
            _verify(fresh, reopened, 10, 70, 30)
            for name, value, expected in (
                ("thickness_mm", 12, (12, 70, 30)),
                ("hole_spacing_x_mm", 60, (12, 60, 30)),
                ("hole_spacing_y_mm", 40, (12, 60, 40)),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                evidence[name] = _verify(fresh, reopened, *expected)
            fresh.save(output / "edited.sc")
            fresh.screenshot(output / "edited.png")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [evidence["initial"]["body"]],
                "edits": evidence,
            },
            indent=2,
        )
    )


def _verify(forge, backend, thickness, sx, sy):
    table = _table(backend)
    expected_parameters = {
        "length_mm": 100,
        "width_mm": 60,
        "thickness_mm": thickness,
        "fillet_mm": 2,
        "hole_diameter_mm": 8,
        "hole_spacing_x_mm": sx,
        "hole_spacing_y_mm": sy,
    }
    assert set(table) == set(expected_parameters)
    for name, value in expected_parameters.items():
        assert table[name]["value"] == pytest.approx(value)
        assert table[name]["unit"] == "mm"
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-50, -30, 0), abs=1e-6)
    assert body.maximum == pytest.approx((50, 30, thickness), abs=1e-6)
    area = 100 * 60 - (4 - math.pi) * 2**2 - 4 * math.pi * 4**2
    assert body.volume_mm3 == pytest.approx(area * thickness, rel=0, abs=1e-4)
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    centers = {
        tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(4)
    }
    assert centers == {(x, y) for x in (-sx / 2, sx / 2) for y in (-sy / 2, sy / 2)}
    return {"body": asdict(body), "parameters": table, "centers": sorted(centers)}
