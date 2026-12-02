"""Native closed contour geometry, command count and save/reopen evidence."""

import json
import math
import os
import time
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Box, Faces, Polygon2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR

STEP = Path(__file__).resolve().parents[2]
POINTS = [(0, 0), (60, 0), (60, 20), (20, 20), (20, 40), (0, 40)]


@pytest.mark.parametrize(
    "case",
    [
        "polygon",
        "polygon_moved",
        "polygon_face",
        "polygon_4",
        "polygon_20",
        "polygon_100",
    ],
)
def test_contour_native(case):
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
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
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    area = 1600
    count = 6
    volume = 0
    if case == "polygon":
        ir = forge.load_file_model(STEP / "examples/polygon/model.py")
    elif case == "polygon_moved":
        model = Polygon2D(POINTS).move(x=5, y=8).extrude(10)
        ir = ModelIR((model.to_ir(),))
        volume = area * 10
    elif case == "polygon_face":
        plate = Box(160, 120, 10)
        with Sketch(plane=plate.face(Faces.TOP)) as sketch:
            Polygon2D(POINTS).move(x=-30, y=-20)
        model = plate - sketch.extrude(through_all=True)
        ir = ModelIR((model.to_ir(),))
        volume = 160 * 120 * 10 - area * 10
    else:
        count = int(case.rsplit("_", 1)[1])
        points = [
            (
                10 * math.cos(2 * math.pi * i / count),
                10 * math.sin(2 * math.pi * i / count),
            )
            for i in range(count)
        ]
        area = count * 50 * math.sin(2 * math.pi / count)
        ir = ModelIR((Polygon2D(points).extrude(10).to_ir(),))
        volume = area * 10
    design = output / "model.sc"
    with forge:
        start = time.perf_counter()
        result = forge.execute(ir)
        elapsed = time.perf_counter() - start
        sketch_id = result.created_sketches[-1]
        observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})
        bodies = forge.measure()
        forge.save(design)
        forge.screenshot(output / "preview.png")
    sent = [c.to_dict() for c in backend.last_commands]
    draw = [c for c in sent if c["command"] == "sketch.line"]
    assert len(draw) == 1
    assert len(draw[0]["params"]["points"]) == count
    assert len(observed["curves"]) == count
    assert len(observed["profiles"]) == 1
    assert observed["profiles"][0]["area_mm2"] == pytest.approx(area, abs=1e-5)
    native_ids = {c["id"] for c in observed["curves"]}
    assert set(observed["profiles"][0]["curves"]) == native_ids
    if volume:
        assert len(bodies) == 1 and bodies[0].closed
        assert bodies[0].volume_mm3 == pytest.approx(volume, abs=1e-4)
    else:
        assert bodies == ()
    if case == "polygon_moved":
        assert bodies[0].minimum == pytest.approx((5, 8, 0))
        assert bodies[0].maximum == pytest.approx((65, 48, 10))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design.resolve())})
        assert fresh.measure() == bodies
        after = _query(reopened, "sketch.inspect", {"sketch": sketch_id})
        assert {c["id"] for c in after["curves"]} == native_ids
        assert after["profiles"][0]["area_mm2"] == pytest.approx(area, abs=1e-5)
    _write(output / "ir.json", ir.to_dict())
    _write(
        output / "execution.json",
        {**asdict(result), "status": "passed", "commands": sent},
    )
    _write(
        output / "verification.json",
        {
            "execution_id": result.execution_id,
            "result": "passed",
            "area_mm2": area,
            "volume_mm3": volume,
            "draw_commands": len(draw),
            "vertices": count,
            "execute_seconds": elapsed,
            "observed": observed,
            "reopened": after,
        },
    )
    _write(output / "session.json", backend.trace)
    _write(output / "reopen-session.json", reopened.trace)


def _query(backend, command, params):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )


def _write(path, value):
    path.write_text(json.dumps(value, indent=2))
