"""Native geometry and parameter-edit evidence for body and feature patterns."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "kind", ["linear", "rectangular", "circular", "feature", "path"]
)
def test_shape_pattern(kind):
    name = f"shape_pattern_{kind}"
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
        _verify(before, kind, 4)
        if kind == "feature":
            _assert_hole_centers(backend, before[0].name, 4)
        if kind == "path":
            assert _centers(before) == {(0, 0, 0), (30, 0, 0), (60, 0, 0), (90, 0, 0)}
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        change = (
            {"name": "pitch_mm", "expression": 50}
            if kind == "path"
            else {"name": "count_count", "expression": 6}
        )
        changed = _query(reopened, "parameters.change", change)
        assert changed["errors"] == []
        after = fresh.measure()
        _verify(after, kind, 4 if kind == "path" else 6)
        if kind == "feature":
            _assert_hole_centers(reopened, after[0].name, 6)
        if kind == "path":
            assert _centers(after) == {(0, 0, 0), (50, 0, 0), (100, 0, 0), (120, 30, 0)}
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


def _verify(bodies, kind, count):
    assert all(body.closed for body in bodies)
    if kind == "feature":
        assert len(bodies) == 1
        assert bodies[0].volume_mm3 == pytest.approx(
            200 * 80 * 10 - count * math.pi * 16 * 10
        )
    else:
        assert len(bodies) == count * (2 if kind == "rectangular" else 1)
        assert all(body.volume_mm3 == pytest.approx(240) for body in bodies)
        centers = _centers(bodies)
        if kind == "linear":
            assert centers == {(i * 30, 0, 0) for i in range(count)}
        elif kind == "rectangular":
            assert centers == {
                (i * 30, j * 20, 0) for i in range(count) for j in range(2)
            }
        elif kind == "circular":
            assert all(math.hypot(x, y) == pytest.approx(30) for x, y, _ in centers)


def _centers(bodies):
    return {
        tuple(round((lo + hi) / 2, 6) for lo, hi in zip(b.minimum, b.maximum))
        for b in bodies
    }


def _assert_hole_centers(backend, body, count):
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    actual = {
        tuple(round(value, 6) for value in face["cylinder"]["origin"][:2])
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(4)
    }
    assert actual == {(-60 + i * 30, 0) for i in range(count)}
