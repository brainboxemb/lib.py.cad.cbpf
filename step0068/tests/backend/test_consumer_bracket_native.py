"""Independent Bracket geometry, native provenance and saved-design edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_consumer_bracket_native():
    output, command = _runtime("consumer_bracket")
    source = Path(__file__).resolve().parents[2] / "examples/consumer_bracket/model.py"
    forge = Forge()
    model = forge.load_file_model(source)
    assert len(model.objects) == 1
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    evidence = {}
    with forge:
        try:
            result = forge.execute(model)
            commands = [c.to_dict() for c in backend.last_commands]
            holes = [c["params"] for c in commands if c["command"] == "solid.hole"]
            assert len(holes) == 2
            assert all("direction" not in p and "depth" not in p for p in holes)
            assert [p["position"] for p in holes] == [[25, -15, 0], [25, -45, 0]]
            (fillet,) = [c for c in commands if c["command"] == "solid.fillet"]
            assert len(fillet["params"]["edges"]) == 1
            evidence["initial"] = _verify(forge, backend, 40, 30, 60, 6, 8)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            _verify(fresh, reopened, 40, 30, 60, 6, 8)
            for name, value, expected in (
                ("length_mm", 45, (45, 30, 60, 6, 8)),
                ("width_mm", 70, (45, 30, 70, 6, 8)),
                ("thickness_mm", 8, (45, 30, 70, 8, 8)),
                ("hole_diameter_mm", 10, (45, 30, 70, 8, 10)),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                evidence[name] = _verify(fresh, reopened, *expected)
            fresh.save(output / "edited.sc")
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
                "bodies": [evidence["initial"]],
                "edits": evidence,
            },
            indent=2,
        )
    )


def _verify(forge, backend, length, height, width, thickness, diameter):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((0, -width, -height))
    assert body.maximum == pytest.approx((length, 0, 0))
    section = thickness * (length + height - thickness)
    section -= 4 * (1 - math.pi / 4)
    removed = 2 * math.pi * (diameter / 2) ** 2 * thickness
    assert body.volume_mm3 == pytest.approx(section * width - removed)
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    centers = {
        tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
        for face in faces
        if face.get("cylinder")
        and face["cylinder"]["radius"] == pytest.approx(diameter / 2)
    }
    assert centers == {(25, -15), (25, -45)}
    table = _table(backend)
    expected = {
        "length_mm": length,
        "height_mm": height,
        "width_mm": width,
        "thickness_mm": thickness,
        "fillet_mm": 2,
        "hole_diameter_mm": diameter,
    }
    assert set(table) == set(expected)
    for name, value in expected.items():
        assert table[name]["value"] == pytest.approx(value)
        assert table[name]["unit"] == "mm"
    return asdict(body)
