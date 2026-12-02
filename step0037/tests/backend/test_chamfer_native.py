"""Native equal and asymmetric chamfer qualification."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import FRONT, LEFT, Axis, Box, Cylinder, Edges, Faces
from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "case, initial, edited, changes",
    [
        ("vertical", 59880, 59730, {"distance_mm": 3}),
        ("asymmetric", 59940, 59887.5, {"distance_mm": 3, "distance2_mm": 5}),
    ],
)
def test_chamfer_native(case, initial, edited, changes):
    name = f"chamfer_{case}"
    folder = STEP / "examples" / name
    output, command = _runtime(name)
    forge = Forge()
    model = forge.load_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (before,) = forge.measure()
        assert before.closed and before.volume_mm3 == pytest.approx(initial)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(reopened, "parameters.change", {"changes": changes})
        assert changed["errors"] == []
        (after,) = fresh.measure()
        assert after.closed and after.name == before.name
        assert after.volume_mm3 == pytest.approx(edited)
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


@pytest.mark.parametrize(
    "case, selector, count",
    [
        ("horizontal", Edges.HORIZONTAL, 8),
        ("all", Edges.ALL, 12),
        ("parallel", Edges.parallel(Axis.Y), 4),
        ("pair", FRONT + LEFT, 1),
        ("top", Edges.from_faces(Faces.TOP), 4),
        ("cylinder", Edges.HORIZONTAL, 2),
        ("hole", [(6, 0, 7.5)], 1),
    ],
)
def test_chamfer_uses_shared_selection(case, selector, count):
    output, command = _runtime("chamfer_selection_" + case)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    source = Box(80, 50, 15)
    if case == "cylinder":
        source = Cylinder(d=20, h=15)
    elif case == "hole":
        source = source - Cylinder(d=12, h=30)
    model = source.chamfer(1, edges=selector)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed and body.volume_mm3 > 0
        (modifier,) = [
            cmd
            for cmd in backend.last_commands
            if isinstance(cmd, EdgeModifierCommand)
        ]
        payload = modifier.to_dict()
        assert payload["command"] == "solid.chamfer"
        assert len(payload["params"]["edges"]) == count
        assert payload["params"]["distance"] == 1
        assert "radius" not in payload["params"]
        assert "distance2" not in payload["params"]
        assert "flip" not in payload["params"]
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
