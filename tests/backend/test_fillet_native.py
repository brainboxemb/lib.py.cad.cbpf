"""Qualify exact fillets and radius recomputation on three practical selections."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "kind, initial, edited",
    [
        ("vertical", 59948.49555921539, 59884.115008234614),
        ("top", 59779.88194080924, 59508.18569905617),
        ("hole", 58268.769288058764, 58222.59526930639),
    ],
)
def test_fillet(kind, initial, edited):
    name = f"fillet_{kind}"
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
        assert len(before) == 1 and before[0].closed
        assert before[0].volume_mm3 == pytest.approx(initial)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "radius_mm", "expression": 3}
        )
        assert changed["errors"] == []
        after = fresh.measure()
        assert len(after) == 1 and after[0].closed
        assert after[0].name == before[0].name
        assert after[0].volume_mm3 == pytest.approx(edited)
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
                "bodies": [asdict(b) for b in before],
                "edited": [asdict(b) for b in after],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
