"""Five native slot profiles in one material-removal fixture."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_slot_family():
    output, command = _runtime("slot_family")
    folder = Path(__file__).resolve().parents[2] / "examples/slot_family"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    radius = (15**2 + 13**2) / (2 * 13)
    sweep = 4 * math.atan2(13, 15)
    area = 8 * (20 + 22 + 20 + radius * sweep + 12 * math.radians(120))
    area += 5 * math.pi * 4**2
    expected = 160 * 120 * 5 - area * 5
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(expected)
        observed = _query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
        )
        assert sum(not c.get("construction") for c in observed["curves"]) == 20
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        (saved,) = fresh.measure()
        assert saved.closed
        assert saved.volume_mm3 == pytest.approx(expected, rel=0, abs=0.02)
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body)],
                "saved_bodies": [asdict(saved)],
                "sketch": observed,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
