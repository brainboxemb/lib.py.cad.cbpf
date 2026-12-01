import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "x"),
    [("independent_bodies", 40), ("overlapping_bodies", 0)],
)
def test_independent_native_bodies(case, x) -> None:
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
    ir = forge.load_model(STEP / "examples" / case / "model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    with forge:
        result = forge.execute(ir)
        bodies = sorted(forge.measure(), key=lambda body: body.volume_mm3)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    assert len(bodies) == 2
    assert {body.name for body in bodies} == set(result.created_bodies)
    assert all(body.closed for body in bodies)
    assert [body.volume_mm3 for body in bodies] == pytest.approx([3000, 24000])
    assert bodies[0].minimum == pytest.approx((x - 5, -5, -15))
    assert bodies[0].maximum == pytest.approx((x + 5, 5, 15))
    assert bodies[1].minimum == pytest.approx((-30, -20, -5))
    assert bodies[1].maximum == pytest.approx((30, 20, 5))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {"result": "passed", "observed": [asdict(body) for body in bodies]},
            indent=2,
        )
    )
