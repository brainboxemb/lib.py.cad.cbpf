"""Independent rounded contours retain geometry, names and distinct native IDs."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.verifies("VER-SC-CMIRROR-REOPEN", id="TEST-SC-CMIRROR-REOPEN")
def test_documented_independent_rounded_contours():
    output, command = _runtime("contour_copy_mirror")
    folder = STEP / "examples/contour_copy_mirror"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})
        identities = _verify(observed)
        assert not forge.measure()
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png", view="top")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        after = _query(reopened, "sketch.inspect", {"sketch": sketch_id})
        assert _verify(after) == identities
    commands = [c.to_dict() for c in backend.last_commands]
    assert sum(c["command"] == "sketch.fillet" for c in commands) == 3
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "execution_id": result.execution_id,
                "result": "passed",
                "observed": observed,
                "reopened": after,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _verify(observed):
    curves = [c for c in observed["curves"] if not c.get("construction")]
    assert len(curves) == 15
    arcs = [c for c in curves if c["type"] == "arc"]
    assert len(arcs) == 3
    centers = sorted(tuple(c["center_at"]) for c in arcs)
    for center, expected in zip(centers, [(-12, 7), (12, 17), (42, 7)], strict=True):
        assert center == pytest.approx(expected, abs=1e-6)
    assert all(c["radius"] == pytest.approx(2) for c in arcs)
    assert len(observed["profiles"]) == 3
    for profile in observed["profiles"]:
        assert profile["area_mm2"] == pytest.approx(96 - 4 + math.pi, abs=1e-5)
        assert len(profile["curves"]) == 5
    return {curve["id"] for curve in curves}
