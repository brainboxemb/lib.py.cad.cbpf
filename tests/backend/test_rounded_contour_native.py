"""Native fillets on convex and concave corners, with identity proof."""

import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Box, Faces, Polygon2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR


@pytest.mark.parametrize(
    "case", ["rounded_rectangle", "rounded_concave", "rounded_face"]
)
def test_rounded_native(case):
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
    correction = 1 - math.pi / 4
    if case == "rounded_concave":
        points = [(0, 0), (60, 0, 5), (60, 20, 2), (20, 20, 8), (20, 40), (0, 40, 10)]
        area = 1600 - correction * (25 + 4 + 100 - 64)
        radii = [2, 5, 8, 10]
    else:
        points = [(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]
        area = 2400 - correction * (9 + 25 + 25)
        radii = [3, 5, 5]
    if case == "rounded_face":
        plate = Box(160, 120, 10)
        with Sketch(plane=plate.face(Faces.TOP)) as sketch:
            Polygon2D(points).move(-30, -20)
        model = plate - sketch.extrude(through_all=True)
        volume = 160 * 120 * 10 - area * 10
    else:
        model = Polygon2D(points).extrude(10)
        volume = area * 10
    ir = ModelIR((model.to_ir(),))
    forge = Forge()
    if case == "rounded_rectangle":
        ir = forge.load_file_model(
            Path(__file__).resolve().parents[2] / "examples/rounded_rectangle/model.py"
        )
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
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
    assert observed["profiles"][0]["area_mm2"] == pytest.approx(area, abs=1e-5)
    arcs = [c for c in observed["curves"] if c["type"] == "arc"]
    assert sorted(c["radius"] for c in arcs) == pytest.approx(radii)
    commands = [c.to_dict() for c in backend.last_commands]
    assert sum(c["command"] == "sketch.line" for c in commands) == 1
    fillets = [c for c in commands if c["command"] == "sketch.fillet"]
    assert len(fillets) == len(radii)
    lines = {c["id"] for c in observed["curves"] if c["type"] == "line"}
    assert len(lines) == len(points)
    assert all(c["params"]["a"] in lines and c["params"]["b"] in lines for c in fillets)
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
