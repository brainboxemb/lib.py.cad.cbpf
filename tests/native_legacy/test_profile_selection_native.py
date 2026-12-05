"""Native profile identity and exact material evidence."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(("method", "holes"), [("select", 2), ("exclude", 61)])
@pytest.mark.verifies(
    "VER-PROFSEL-NATIVE-GRID-COUNT", id="TEST-PROFSEL-NATIVE-GRID-COUNT"
)
def test_grid_selection(method, holes):
    name = f"profile_grid_{method}"
    output, command = _runtime(name)
    forge = Forge()
    folder = STEP / "examples" / name
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (before,) = forge.measure()
        assert before.volume_mm3 == pytest.approx(
            700 * 540 * 15 - holes * math.pi * 100 * 15
        )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "width_cm", "expression": "85 cm"}
        )
        assert changed["errors"] == []
        (after,) = fresh.measure()
        assert after.volume_mm3 == pytest.approx(
            850 * 540 * 15 - holes * math.pi * 100 * 15
        )
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(before)],
                "edited": [asdict(after)],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("region", ["outside", "inside", "both"])
@pytest.mark.verifies(
    "VER-PROFSEL-NATIVE-NESTED-POINTS", id="TEST-PROFSEL-NATIVE-NESTED-POINTS"
)
def test_exact_nested_points(region):
    name = f"profile_points_{region}"
    output, command = _runtime(name)
    folder = STEP / "examples" / name
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        before = forge.measure()
        assert all(body.closed for body in before)
        assert sum(b.volume_mm3 for b in before) == pytest.approx(_volume(region, 8))
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "hole_mm", "expression": "12 mm"}
        )
        assert changed["errors"] == []
        after = fresh.measure()
        assert all(body.closed for body in after)
        assert sum(b.volume_mm3 for b in after) == pytest.approx(_volume(region, 12))
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in before],
                "edited": [asdict(body) for body in after],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _volume(region, diameter):
    disk = math.pi * (diameter / 2) ** 2
    return {"outside": 2400 - disk, "inside": disk, "both": 2400}[region] * 10
