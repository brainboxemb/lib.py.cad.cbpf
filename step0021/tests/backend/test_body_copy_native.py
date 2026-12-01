import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_native_copy_retains_one_source_history_and_independent_geometry():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/body_copy"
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
    forge.configure_logging(output / "logs")
    ir = forge.load_model(STEP / "examples/body_copy/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    assert result.created_bodies == ("Left", "RightPlate")
    assert len(result.created_features) == 1
    assert len(bodies) == 2
    assert all(body.closed for body in bodies)
    assert [body.name for body in bodies] == ["Left", "RightPlate"]
    assert bodies[0].volume_mm3 == pytest.approx(24000 - 160 * math.pi)
    assert bodies[1].volume_mm3 == pytest.approx(24000 - 200 * math.pi)
    assert bodies[0].minimum == pytest.approx((-30, -20, -5))
    assert bodies[0].maximum == pytest.approx((30, 20, 5))
    assert bodies[1].minimum == pytest.approx((70, -20, -5))
    assert bodies[1].maximum == pytest.approx((130, 20, 5))
    commands = [item.to_dict() for item in backend.last_commands]
    assert [item["command"] for item in commands] == [
        "solid.box",
        "solid.cylinder",
        "solid.move",
        "body.rename",
        "solid.move",
        "solid.cylinder",
    ]
    assert commands[2]["params"]["copy"] is True
    assert commands[2]["params"]["bodies"] == ["Left"]
    assert commands[5]["params"]["targets"] == ["RightPlate"]
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        assert sorted(fresh.measure(), key=lambda body: body.minimum) == bodies
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {**asdict(result), "status": "passed", "translated_commands": commands},
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "observed": [asdict(body) for body in bodies],
                "source_realizations": 1,
                "native_copy_count": 1,
            },
            indent=2,
        )
    )
