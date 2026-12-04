"""Native mixed paths: exact arcs, fillets, command batching and history."""

import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import ArcBy, Box, Close, Faces, Left, Path2D, Right, Sketch, Start, Up
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("case", ["path_mixed", "path_absolute", "path_face"])
def test_mixed_path_native(case):
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    runtime = json.loads((output.parents[1] / "runtime.json").read_text())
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
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    theta = 2 * math.asin(10 / 12.5)
    area = (
        1600 + 0.5 * 12.5**2 * (theta - math.sin(theta)) - (25 - 4) * (1 - math.pi / 4)
    )
    if case == "path_absolute":
        area = 800 + 50 * math.pi
    if case == "path_face":
        plate = Box(160, 120, 10)
        with Sketch(plane=plate.face(Faces.TOP)) as sketch:
            Path2D(
                [
                    Start(0, 0),
                    Right(60),
                    ArcBy(through=(5, 10), end=(0, 20)),
                    Left(40),
                    Up(20, radius=2),
                    Left(20, radius=5),
                    Close(),
                ]
            ).move(-30, -20)
        model = plate - sketch.extrude(through_all=True)
        ir = ModelIR((model.to_ir(),))
        volume = 160 * 120 * 10 - area * 10
    else:
        ir = forge.load_file_model(STEP / "examples" / case / "model.py")
        volume = area * 10
    design = output / "model.sc"
    with forge:
        result = forge.execute(ir)
        identity = result.created_sketches[-1]
        observed = _query(backend, "sketch.inspect", {"sketch": identity})
        bodies = forge.measure()
        forge.save(design)
        forge.screenshot(output / "preview.png")
    assert len(bodies) == 1 and bodies[0].closed
    assert bodies[0].volume_mm3 == pytest.approx(volume, abs=1e-4)
    assert len(observed["profiles"]) == 1
    assert observed["profiles"][0]["area_mm2"] == pytest.approx(area, abs=1e-5)
    radii = [10] if case == "path_absolute" else [2, 5, 12.5]
    assert sorted(
        c["radius"] for c in observed["curves"] if c["type"] == "arc"
    ) == pytest.approx(radii)
    commands = [c.to_dict() for c in backend.last_commands]
    assert sum(c["command"] == "sketch.line" for c in commands) == 2
    assert sum(c["command"] == "sketch.arc.three_point" for c in commands) == 1
    assert sum(c["command"] == "sketch.fillet" for c in commands) == len(radii) - 1
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design.resolve())})
        assert fresh.measure() == bodies
        after = _query(reopened, "sketch.inspect", {"sketch": identity})
        assert {c["id"] for c in after["curves"]} == {
            c["id"] for c in observed["curves"]
        }
    _write(output / "ir.json", ir.to_dict())
    _write(
        output / "execution.json",
        {**asdict(result), "status": "passed", "commands": commands},
    )
    _write(
        output / "verification.json",
        {
            "execution_id": result.execution_id,
            "result": "passed",
            "expected_area": area,
            "expected_volume": volume,
            "observed": observed,
            "reopened": after,
        },
    )
    _write(output / "session.json", backend.trace)


def _query(backend, command, params):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )


def _write(path, value):
    path.write_text(json.dumps(value, indent=2))
