"""Native support geometry, history and upstream edit evidence."""

import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Box, Circle2D, Component, Faces, Rectangle2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "volume"),
    [
        ("face_through", 24000 - 160 * math.pi),
        ("face_finite", 24000 - 80 * math.pi),
        ("face_join", 24000 + 320 * math.pi),
        ("datum_cut", 24000 - 80 * math.pi),
        ("upstream_edit", 24000 - 160 * math.pi),
        ("side", 24000 - 960 * math.pi),
        ("moved_component", 24000 - 160 * math.pi),
    ],
)
def test_native_supported_sketch(case, volume):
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
    if case == "face_through":
        ir = forge.load_file_model(STEP / "examples/face_through/model.py")
    elif case == "moved_component":
        with Component("Part") as part:
            Box(60, 40, 10, name="Neighbor").move(x=20, y=5, z=-10)
            plate = Box(60, 40, 10, name="Plate").move(x=20, y=5, z=3)
            with Sketch("Hole", plane=plate.face(Faces.TOP)) as sketch:
                Circle2D(d=8).move(x=10, y=5)
            model = plate - sketch.extrude(through_all=True)
        ir = ModelIR((part.to_ir(),))
    else:
        plate = Box(60, 40, 10, name="Plate")
        if case == "upstream_edit":
            with Sketch("Base") as base:
                Rectangle2D(60, 40)
            plate = base.extrude(10, name="Plate")
        support = (
            plate.top
            if case == "datum_cut"
            else plate.face(Faces.RIGHT if case == "side" else Faces.TOP)
        )
        with Sketch("Hole", plane=support) as sketch:
            Circle2D(d=8)
        if case == "face_join":
            model = plate + sketch.extrude(20)
        elif case in {"face_finite", "datum_cut"}:
            model = plate - sketch.extrude(-5)
        else:
            model = plate - sketch.extrude(through_all=True)
        ir = ModelIR((model.to_ir(),))
    design = output / "model.sc"
    with forge:
        result = forge.execute(ir)
        bodies = forge.measure()
        sketch_id = result.created_sketches[-1]
        inspected = _query(backend, "sketch.inspect", {"sketch": sketch_id})
        history = _query(backend, "document.inspect", {"timeline": "summary"})
        forge.save(design)
        forge.screenshot(output / "preview.png")
    ordered = sorted(bodies, key=lambda body: body.volume_mm3)
    assert len(ordered) == (2 if case == "moved_component" else 1)
    assert all(body.closed for body in ordered)
    assert ordered[0].volume_mm3 == pytest.approx(volume, abs=1e-5)
    if case == "moved_component":
        assert ordered[1].volume_mm3 == pytest.approx(24000)
        assert ordered[0].minimum == pytest.approx((-10, -15, -2))
        assert ordered[0].maximum == pytest.approx((50, 25, 8))
        assert inspected["plane"]["origin"][2] == pytest.approx(8)
        (part_result,) = result.created_components
        assert set(part_result.bodies) == set(result.created_bodies)
    assert len(inspected["curves"]) == 1
    assert len(inspected["profiles"]) == 1
    commands = [c.to_dict() for c in backend.last_commands]
    if case != "datum_cut":
        extrude = [c["params"] for c in commands if c["command"] == "solid.extrude"][-1]
        assert extrude["targets"] == [result.created_bodies[-1]]
        assert extrude["operation"] == ("join" if case == "face_join" else "cut")
        if case in {"face_through", "upstream_edit", "side", "moved_component"}:
            assert extrude["through_all"] is True
            assert "distance" not in extrude
        assert sum(c["command"] == "solid.box" for c in commands) == (
            0 if case == "upstream_edit" else 2 if case == "moved_component" else 1
        )
        assert not any(c["command"] == "solid.combine" for c in commands)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design.resolve())})
        assert fresh.measure() == bodies
        after = _query(reopened, "sketch.inspect", {"sketch": sketch_id})
        assert after["plane"] == inspected["plane"]
        if case == "upstream_edit":
            _query(
                reopened,
                "timeline.edit",
                {"feature": result.created_features[0], "set": {"extent.distance": 15}},
            )
            changed = fresh.measure()
            assert changed[0].volume_mm3 == pytest.approx(36000 - 240 * math.pi)
            attached = _query(reopened, "sketch.inspect", {"sketch": sketch_id})
            assert attached["plane"]["origin"][2] == pytest.approx(15)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {**asdict(result), "status": "passed", "commands": commands}, indent=2
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "bodies": [asdict(b) for b in bodies],
                "sketch": inspected,
                "history": history,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _query(backend, command, params):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )
