import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_real_solidcraft_box() -> None:
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text(encoding="utf-8"))
    output = evidence / "examples/single_box"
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
    ir = forge.load_model(STEP / "examples/model.py")
    (output / "ir.json").write_text(
        json.dumps(ir.to_dict(), indent=2), encoding="utf-8"
    )
    result = forge.execute(ir, SolidCraftBackend(command), output)
    body = result.bodies[0]
    checks = {
        "body_count": len(result.bodies) == 1,
        "closed": body.closed,
        "volume_mm3": body.volume_mm3 == pytest.approx(24000.0, abs=1e-5),
        "minimum": body.minimum == pytest.approx((-30.0, -20.0, 0.0), abs=1e-6),
        "maximum": body.maximum == pytest.approx((30.0, 20.0, 10.0), abs=1e-6),
    }
    verification = {
        "execution_id": result.execution_id,
        "expected": {
            "body_count": 1,
            "closed": True,
            "volume_mm3": 24000.0,
            "minimum": [-30, -20, 0],
            "maximum": [30, 20, 10],
        },
        "observed": {"body_count": len(result.bodies), **asdict(body)},
        "tolerances": {"volume_mm3": 1e-5, "coordinates_mm": 1e-6},
        "checks": checks,
        "result": "passed" if all(checks.values()) else "failed",
    }
    (output / "verification.json").write_text(
        json.dumps(verification, indent=2), encoding="utf-8"
    )
    execution = json.loads((output / "execution.json").read_text(encoding="utf-8"))
    assert execution["command_types"] == ["BoxCommand"]
    sent = [
        item["request"]["params"]["arguments"]
        for item in execution["trace"]
        if item.get("request", {}).get("params", {}).get("name") == "execute"
    ]
    assert sent == execution["translated_commands"]
    assert all(checks.values()), verification
    assert result.design.stat().st_size > 0
    assert result.preview.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
