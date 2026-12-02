"""Native curved slot evidence, including actual through cuts."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


@pytest.mark.parametrize(
    ("case", "sweep"),
    [("arc_center_slot", 120), ("arc_three_point_slot", 180)],
)
def test_curved_slot_examples(case, sweep):
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            80 * 80 * 5 - _area(20, sweep, 6) * 5
        )
        observed = _query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
        )
        assert sum(not c.get("construction") for c in observed["curves"]) == 4
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "execution_id": result.execution_id,
             "bodies": [asdict(body)], "sketch": observed},
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def test_symbolic_radius_width_sweep_after_reopen():
    output, command = _runtime("curved_slot_edit")
    forge = Forge()
    model = forge.load_model(
        "from forge import SlotArcCenter2D\n"
        "radius_mm = 30\nwidth_mm = 6\nangle_deg = 120\n"
        "model = SlotArcCenter2D((0, 0), (radius_mm, 0), width_mm, "
        "sweep=angle_deg).extrude(5)\n"
    )
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(model)
        assert forge.measure()[0].volume_mm3 == pytest.approx(_area(30, 120, 6) * 5)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value, r, angle, width in (
            ("radius_mm", 40, 40, 120, 6),
            ("angle_deg", 150, 40, 150, 6),
            ("width_mm", 8, 40, 150, 8),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            assert set(_table(reopened)) == {"radius_mm", "angle_deg", "width_mm"}
            (body,) = fresh.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx(_area(r, angle, width) * 5)
        fresh.save(output / "edited.sc")


def _area(radius, sweep, width):
    return radius * math.radians(sweep) * width + math.pi * (width / 2) ** 2
