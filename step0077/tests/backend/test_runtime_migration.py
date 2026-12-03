"""Open and edit a qualified SolidCraft 0.50 design with the current runtime."""

import json
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table, _verify_box

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "parameter_box_050.sc"


def test_open_and_edit_previous_runtime_design():
    output, command = _runtime("parameter_box_migration")
    original = output / "original_050.sc"
    original.write_bytes(FIXTURE.read_bytes())
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        _query(backend, "doc.open", {"path": str(original)})
        before = forge.measure()
        _verify_box(before, (54, 57, 10))
        table = _table(backend)
        assert set(table["inner_mm"]["uses"]) == {"width_mm", "wall_mm"}
        assert table["inner_mm"]["value"] == pytest.approx(54)
        result = _query(
            backend, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert result["errors"] == [] and result["recomputed"] >= 1
        after = forge.measure()
        _verify_box(after, (74, 77, 10))
        assert before[0].name == after[0].name
        assert _table(backend)["inner_mm"]["value"] == pytest.approx(74)
        forge.save(output / "migrated_0541.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "migrated_0541.sc")})
        assert fresh.measure() == after
        changed = _query(
            reopened, "parameters.change", {"name": "scale_ratio", "expression": 3}
        )
        assert changed["errors"] == []
        final = fresh.measure()
        _verify_box(final, (74, 77, 15))
        assert final[0].name == before[0].name
        fresh.save(output / "edited_0541.sc")
    assert original.read_bytes() == FIXTURE.read_bytes()
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
