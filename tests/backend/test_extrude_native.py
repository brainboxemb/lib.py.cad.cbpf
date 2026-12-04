"""Native qualification for the S12 extrusion examples."""

import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "volume", "minimum", "maximum"),
    [
        ("extrude_positive", 96000, (-30, -20, 0), (30, 20, 40)),
        ("extrude_negative", 96000, (-30, -20, -40), (30, 20, 0)),
        ("extrude_symmetric", 96000, (-30, -20, -20), (30, 20, 20)),
        ("extrude_interval", 96000, (-30, -20, -10), (30, 20, 30)),
        ("extrude_xz", 96000, (-30, 0, -20), (30, 40, 20)),
        ("extrude_tube", 360 * math.pi, (-5, -5, 0), (5, 5, 40)),
        ("extrude_cut", 96000 - 4000 * math.pi, (-30, -20, 0), (30, 20, 40)),
        ("extrude_union", 96000, (-30, -20, 0), (30, 20, 40)),
        ("extrude_intersection", 4000 * math.pi, (-10, -10, 0), (10, 10, 40)),
    ],
)
def test_native_extrusion(case, volume, minimum, maximum):
    """Check independent analytic geometry, native history and saved design."""
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text(encoding="utf-8"))
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = (
        "docker",
        "run",
        "--rm",
        "-i",
        "--network",
        "none",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-e",
        "HOME=/tmp",
        "-v",
        f"{output}:{output}",
        runtime["image_id"],
        "solidcraft-cli",
    )
    forge = Forge()
    ir = forge.load_file_model(STEP / "examples" / case / "model.py")
    _write(output / "ir.json", ir.to_dict())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    execution = {"status": "failed", "backend": "solidcraft", "simulated": False}
    try:
        with forge:
            result = forge.execute(ir)
            execution["execution_id"] = result.execution_id
            assert not result.simulated
            assert len(result.created_sketches) == len(result.created_features) == 1
            sketch_id = result.created_sketches[0]
            sketch = _query(backend, "sketch.inspect", {"sketch": sketch_id})
            history = _query(backend, "document.inspect", {"timeline": "summary"})
            bodies = forge.measure()
            forge.save(design)
            forge.screenshot(output / "preview.png", width=720, height=540)
        reopened = SolidCraftBackend(command, workspace=output)
        fresh = Forge()
        fresh.configure_backend(reopened)
        with fresh:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            after = fresh.measure()
            after_sketch = _query(reopened, "sketch.inspect", {"sketch": sketch_id})
            after_history = _query(
                reopened, "document.inspect", {"timeline": "summary"}
            )
        _write(output / "reopen-session.json", reopened.trace)
        sent = [item.to_dict() for item in backend.last_commands]
        extrusion = sent[-1]
        assert extrusion["command"] == "solid.extrude"
        params = extrusion["params"]
        checks = {
            "geometry": _matches(bodies, volume, minimum, maximum),
            "reopened_geometry": _matches(after, volume, minimum, maximum),
            "body_identity": result.created_bodies == tuple(b.name for b in bodies),
            "sketch_identity": sketch["id"] == sketch_id == params["sketch"],
            "history": len(history["sketches"]) == 1 and len(history["timeline"]) == 2,
            "reopened_history": len(after_history["sketches"]) == 1
            and len(after_history["timeline"]) == 2,
            "reopened_sketch": after_sketch["id"] == sketch_id
            and after_sketch["name"] == sketch["name"]
            and after_sketch["world_plane"] == sketch["world_plane"],
            "native_extrusion_count": sum(
                item["command"] == "solid.extrude" for item in sent
            )
            == 1,
            "interval": case != "extrude_interval"
            or (params["distance"] == 30 and params["distance2"] == 10),
        }
        verification = {
            "execution_id": result.execution_id,
            "expected": {
                "body_count": 1,
                "volume_mm3": volume,
                "minimum": minimum,
                "maximum": maximum,
                "sketch_count": 1,
                "history_count": 2,
            },
            "observed": {
                "bodies": [asdict(b) for b in bodies],
                "sketch": sketch,
                "history": history,
                "features": result.created_features,
            },
            "reopened": {
                "bodies": [asdict(b) for b in after],
                "sketch": after_sketch,
                "history": after_history,
            },
            "checks": checks,
            "result": "passed" if all(checks.values()) else "failed",
        }
        _write(output / "verification.json", verification)
        assert all(checks.values()), verification
        assert design.stat().st_size > 0
        assert (output / "preview.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        execution["status"] = "passed"
    finally:
        execution["translated_commands"] = [c.to_dict() for c in backend.last_commands]
        execution["command_types"] = [type(c).__name__ for c in backend.last_commands]
        _write(output / "execution.json", execution)
        _write(output / "session.json", backend.trace)
        (output / "solidcraft.stderr.log").write_text(backend.stderr, encoding="utf-8")


def _matches(bodies, volume, minimum, maximum):
    return (
        len(bodies) == 1
        and bodies[0].closed
        and bodies[0].volume_mm3 == pytest.approx(volume, abs=1e-5)
        and bodies[0].minimum == pytest.approx(minimum, abs=1e-6)
        and bodies[0].maximum == pytest.approx(maximum, abs=1e-6)
    )


def _query(backend, command, params):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )


def _write(path, value):
    path.write_text(json.dumps(value, indent=2), encoding="utf-8")
